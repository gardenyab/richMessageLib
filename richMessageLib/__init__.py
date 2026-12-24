import re

from typing import Any
from aiogram.methods import SendMessage, SendRichMessage, EditMessageText
from .richToMessage import richToHtml
from aiogram.types import InlineKeyboardMarkup, ChatIdUnion, EphemeralMessageParameters, InputMediaAudio, InputMediaDocument, InputMediaPhoto, InputMediaVideo, InputRichMessage, InputRichMessageMedia, LinkPreviewOptions, Message, MessageEntity, ReplyMarkupUnion, ReplyParameters, SuggestedPostParameters
from aiogram import Bot
from aiogram.utils.text_decorations import html_decoration
from aiogram.client.default import Default

_RICH_TAGS = (
    "figure",
    "tg-button",
    "tg-button-row",
    "img",
    "video",
    "audio",
    "tg-document",
    "figcaption",
    "h1", "h2", "h3", "h4", "h5", "h6",
    "hr",
    "p",
    "table", "tr", "td", "th",
    "aside",
    "cite",
    "tg-map",
    "tg-math", "tg-math-block",
    "details", "summary",
    "footer",
    "tg-thinking",
    "tg-collage", "tg-slideshow",
    "mark",
    "tg-reference",
    "sub", "sup",
    "ol", "ul", "li",
    "input",
)

_RICH_TAG_RE = re.compile(
    rf"<(?:{'|'.join(_RICH_TAGS)})(?:\s|>|/)",
    re.IGNORECASE,
)

_CODE_BLOCK_RE = re.compile(
    r"<(pre|code)(?:\s[^>]*)?>.*?</\1>",
    re.IGNORECASE | re.DOTALL,
)

def isRich(htmlText: str) -> bool:
    if not isinstance(htmlText, str):
        return False
    stripped = _CODE_BLOCK_RE.sub("", htmlText)
    return _RICH_TAG_RE.search(stripped) is not None

def findFileIds(htmlText: str) -> dict | None:
    if not isRich(htmlText): return None
    stripped = _CODE_BLOCK_RE.sub("", htmlText)
    return {
        "photo": list(set(re.findall(r"tg://photo\?id=([^'\">\s&]+)", stripped))),
        "document": list(set(re.findall(r"tg://document\?id=([^'\">\s&]+)", stripped))),
        "video": list(set(re.findall(r"tg://video\?id=([^'\">\s&]+)", stripped))),
        "audio": list(set(re.findall(r"tg://audio\?id=([^'\">\s&]+)", stripped)))
    }

_CODE_OR_MEDIA_RE = re.compile(
    r"""(<(pre|code)(?:\s[^>]*)?>.*?</\2>)|(src\s*=\s*['"])tg://(photo|video|document|audio)\?id=([^'">\s&]+)(['"])""",
    re.IGNORECASE | re.DOTALL,
)
_MEDIA_TYPES = {
    "photo": InputMediaPhoto,
    "video": InputMediaVideo,
    "document": InputMediaDocument,
    "audio": InputMediaAudio,
}

def prepareRichMessage(htmlText: str) -> tuple[str, list[InputRichMessageMedia] | None]:
    id_map: dict[tuple[str, str], str] = {}
    media: list[InputRichMessageMedia] = []

    def _replace(match: re.Match[str]) -> str:
        if match.group(1) is not None:
            return match.group(1)
        prefix, kind, file_id, suffix = (
            match.group(3),
            match.group(4).lower(),
            match.group(5),
            match.group(6),
        )
        key = (kind, file_id)
        short_id = id_map.get(key)
        if short_id is None:
            short_id = f"m{len(id_map)}"
            id_map[key] = short_id
            media.append(
                InputRichMessageMedia(
                    id=short_id,
                    media=_MEDIA_TYPES[kind](media=file_id),
                )
            )
        return f"{prefix}tg://{kind}?id={short_id}{suffix}"

    rewritten = _CODE_OR_MEDIA_RE.sub(_replace, htmlText)
    return rewritten, (media or None)

def initMedia(htmlText: str) -> list | None:
    if not isRich(htmlText):
        return None
    _, media = prepareRichMessage(htmlText)
    return media

def _html_text(self) -> str:
    if self.rich_message is not None: return richToHtml(self.rich_message)
    else: return self._unparse_entities(html_decoration)

def _reply(
    self,
    text: str,
    parse_mode: str | Default | None = Default("parse_mode"),
    entities: list[MessageEntity] | None = None,
    link_preview_options: LinkPreviewOptions | Default | None = Default("link_preview"),
    disable_notification: bool | None = None,
    protect_content: bool | Default | None = Default("protect_content"),
    allow_paid_broadcast: bool | None = None,
    message_effect_id: str | None = None,
    suggested_post_parameters: SuggestedPostParameters | None = None,
    reply_markup: ReplyMarkupUnion | None = None,
    callback_query_id: str | None = None,
    allow_sending_without_reply: bool | None = None,
    disable_web_page_preview: bool | Default | None = Default("link_preview_is_disabled"),
    **kwargs: Any,
) -> SendMessage:
    """
    Shortcut for method :class:`aiogram.methods.send_message.SendMessage`
    will automatically fill method attributes:

    - :code:`chat_id`
    - :code:`message_thread_id`
    - :code:`business_connection_id`
    - :code:`direct_messages_topic_id`
    - :code:`reply_parameters`
    - :code:`ephemeral_message_parameters`

    Use this method to send text messages. On success, the sent :class:`aiogram.types.message.Message` is returned.

    Source: https://core.telegram.org/bots/api#sendmessage

    :param text: Text of the message to be sent, 1-4096 characters after entities parsing
    :param parse_mode: Mode for parsing entities in the message text. See `formatting options <https://core.telegram.org/bots/api#formatting-options>`_ for more details
    :param entities: A JSON-serialized list of special entities that appear in message text, which can be specified instead of *parse_mode*
    :param link_preview_options: Link preview generation options for the message
    :param disable_notification: Sends the message `silently <https://telegram.org/blog/channels-2-0#silent-messages>`_. Users will receive a notification with no sound
    :param protect_content: Protects the contents of the sent message from forwarding and saving
    :param allow_paid_broadcast: Pass :code:`True` to allow up to 1000 messages per second, ignoring `broadcasting limits <https://core.telegram.org/bots/faq#how-can-i-message-all-of-my-bot-39s-subscribers-at-once>`_ for a fee of 0.1 Telegram Stars per message. The relevant Stars will be withdrawn from the bot's balance
    :param message_effect_id: Unique identifier of the message effect to be added to the message; for private chats only
    :param suggested_post_parameters: A JSON-serialized object containing the parameters of the suggested post to send; for direct messages chats only. If the message is sent as a reply to another suggested post, then that suggested post is automatically declined
    :param reply_markup: Additional interface options. A JSON-serialized object for an `inline keyboard <https://core.telegram.org/bots/features#inline-keyboards>`_, `custom reply keyboard <https://core.telegram.org/bots/features#keyboards>`_, instructions to remove a reply keyboard or to force a reply from the user
    :param callback_query_id: For outgoing ephemeral messages, identifier of the callback query which triggerred the message if any
    :param allow_sending_without_reply: Pass :code:`True` if the message should be sent even if the specified replied-to message is not found
    :param disable_web_page_preview: Disables link previews for links in this message
    :return: instance of method :class:`aiogram.methods.send_message.SendMessage`
    """
    # DO NOT EDIT MANUALLY!!!
    # This method was auto-generated via `butcher`

    assert self.chat is not None, (
        "This method can be used only if chat is present in the message."
    )

    if isRich(text):
        html_text, media = prepareRichMessage(text)
        return SendRichMessage(
                chat_id=self.chat.id,
                message_thread_id=self.message_thread_id if self.is_topic_message else None,
                business_connection_id=self.business_connection_id,
                direct_messages_topic_id=(
                    self.direct_messages_topic.topic_id if self.direct_messages_topic else None
                ),
                reply_parameters=self.as_reply_parameters(),
                ephemeral_message_parameters=self.as_ephemeral_message_parameters(),
                rich_message=InputRichMessage(html=html_text, media=media),
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_markup=reply_markup,
                **kwargs,
            ).as_(self._bot)

    return SendMessage(
        chat_id=self.chat.id,
        message_thread_id=self.message_thread_id if self.is_topic_message else None,
        business_connection_id=self.business_connection_id,
        direct_messages_topic_id=(
            self.direct_messages_topic.topic_id if self.direct_messages_topic else None
        ),
        reply_parameters=self.as_reply_parameters(),
        ephemeral_message_parameters=self.as_ephemeral_message_parameters(),
        text=text,
        parse_mode=parse_mode,
        entities=entities,
        link_preview_options=link_preview_options,
        disable_notification=disable_notification,
        protect_content=protect_content,
        allow_paid_broadcast=allow_paid_broadcast,
        message_effect_id=message_effect_id,
        suggested_post_parameters=suggested_post_parameters,
        reply_markup=reply_markup,
        callback_query_id=callback_query_id,
        allow_sending_without_reply=allow_sending_without_reply,
        disable_web_page_preview=disable_web_page_preview,
        **kwargs,
    ).as_(self._bot)

async def _send_message(
    self,
    chat_id: ChatIdUnion | None,
    text: str,
    business_connection_id: str | None = None,
    message_thread_id: int | None = None,
    direct_messages_topic_id: int | None = None,
    parse_mode: str | Default | None = Default("parse_mode"),
    entities: list[MessageEntity] | None = None,
    link_preview_options: LinkPreviewOptions | Default | None = Default("link_preview"),
    disable_notification: bool | None = None,
    protect_content: bool | Default | None = Default("protect_content"),
    allow_paid_broadcast: bool | None = None,
    message_effect_id: str | None = None,
    suggested_post_parameters: SuggestedPostParameters | None = None,
    reply_parameters: ReplyParameters | None = None,
    reply_markup: ReplyMarkupUnion | None = None,
    ephemeral_message_parameters: EphemeralMessageParameters | None = None,
    receiver_user_id: int | None = None,
    callback_query_id: str | None = None,
    allow_sending_without_reply: bool | None = None,
    disable_web_page_preview: bool | Default | None = Default("link_preview_is_disabled"),
    reply_to_message_id: int | None = None,
    request_timeout: int | None = None,
) -> Message:
    """
    Use this method to send text messages. On success, the sent :class:`aiogram.types.message.Message` is returned.

    Source: https://core.telegram.org/bots/api#sendmessage

    :param chat_id: Unique identifier for the target chat or username of the target bot, supergroup, or channel in the format :code:`@username`; required unless the message is sent as an ephemeral reply to a callback query
    :param text: Text of the message to be sent, 1-4096 characters after entities parsing
    :param business_connection_id: Unique identifier of the business connection on behalf of which the message will be sent
    :param message_thread_id: Unique identifier for the target message thread (topic) of a forum; for forum supergroups and private chats of bots with forum topic mode enabled only
    :param direct_messages_topic_id: Identifier of the direct messages topic to which the message will be sent; required if the message is sent to a direct messages chat
    :param parse_mode: Mode for parsing entities in the message text. See `formatting options <https://core.telegram.org/bots/api#formatting-options>`_ for more details.
    :param entities: A JSON-serialized list of special entities that appear in message text, which can be specified instead of *parse_mode*
    :param link_preview_options: Link preview generation options for the message
    :param disable_notification: Sends the message `silently <https://telegram.org/blog/channels-2-0#silent-messages>`_. Users will receive a notification with no sound.
    :param protect_content: Protects the contents of the sent message from forwarding and saving
    :param allow_paid_broadcast: Pass :code:`True` to allow up to 1000 messages per second, ignoring `broadcasting limits <https://core.telegram.org/bots/faq#how-can-i-message-all-of-my-bot-39s-subscribers-at-once>`_ for a fee of 0.1 Telegram Stars per message. The relevant Stars will be withdrawn from the bot's balance.
    :param message_effect_id: Unique identifier of the message effect to be added to the message; for private chats only
    :param suggested_post_parameters: A JSON-serialized object containing the parameters of the suggested post to send; for direct messages chats only. If the message is sent as a reply to another suggested post, then that suggested post is automatically declined.
    :param reply_parameters: Description of the message to reply to
    :param reply_markup: Additional interface options. A JSON-serialized object for an `inline keyboard <https://core.telegram.org/bots/features#inline-keyboards>`_, `custom reply keyboard <https://core.telegram.org/bots/features#keyboards>`_, instructions to remove a reply keyboard or to force a reply from the user.
    :param ephemeral_message_parameters: A JSON-serialized object containing the parameters of the ephemeral message to send
    :param receiver_user_id: For outgoing ephemeral messages, unique identifier of the user who will receive the message; for group and supergroup chats only. It is not guaranteed that the user will receive the message, especially if they are offline. See `ephemeral message sending <https://core.telegram.org/bots/api#ephemeral-messages-and-commands>`_ for more details.
    :param callback_query_id: For outgoing ephemeral messages, identifier of the callback query which triggerred the message if any
    :param allow_sending_without_reply: Pass :code:`True` if the message should be sent even if the specified replied-to message is not found
    :param disable_web_page_preview: Disables link previews for links in this message
    :param reply_to_message_id: If the message is a reply, ID of the original message
    :param request_timeout: Request timeout
    :return: On success, the sent :class:`aiogram.types.message.Message` is returned.
    """

    if isRich(text):
        html_text, media = prepareRichMessage(text)
        call = SendRichMessage(
            chat_id=chat_id,
            rich_message=InputRichMessage(html=html_text, media=media),
            business_connection_id=business_connection_id,
            message_thread_id=message_thread_id,
            direct_messages_topic_id=direct_messages_topic_id,
            disable_notification=disable_notification,
            protect_content=protect_content,
            allow_paid_broadcast=allow_paid_broadcast,
            message_effect_id=message_effect_id,
            suggested_post_parameters=suggested_post_parameters,
            reply_parameters=reply_parameters,
            reply_markup=reply_markup,
            ephemeral_message_parameters=ephemeral_message_parameters,
        )
        return await self(call, request_timeout=request_timeout)

    call = SendMessage(
        chat_id=chat_id,
        text=text,
        business_connection_id=business_connection_id,
        message_thread_id=message_thread_id,
        direct_messages_topic_id=direct_messages_topic_id,
        parse_mode=parse_mode,
        entities=entities,
        link_preview_options=link_preview_options,
        disable_notification=disable_notification,
        protect_content=protect_content,
        allow_paid_broadcast=allow_paid_broadcast,
        message_effect_id=message_effect_id,
        suggested_post_parameters=suggested_post_parameters,
        reply_parameters=reply_parameters,
        reply_markup=reply_markup,
        ephemeral_message_parameters=ephemeral_message_parameters,
        receiver_user_id=receiver_user_id,
        callback_query_id=callback_query_id,
        allow_sending_without_reply=allow_sending_without_reply,
        disable_web_page_preview=disable_web_page_preview,
        reply_to_message_id=reply_to_message_id,
    )
    return await self(call, request_timeout=request_timeout)

def _edit_text(
    self,
    text: str | None = None,
    inline_message_id: str | None = None,
    parse_mode: str | Default | None = Default("parse_mode"),
    entities: list[MessageEntity] | None = None,
    link_preview_options: LinkPreviewOptions | Default | None = Default("link_preview"),
    reply_markup: InlineKeyboardMarkup | None = None,
    rich_message: InputRichMessage | None = None,
    disable_web_page_preview: bool | Default | None = Default("link_preview_is_disabled"),
    **kwargs: Any,
) -> EditMessageText:
    """
    Shortcut for method :class:`aiogram.methods.edit_message_text.EditMessageText`
    will automatically fill method attributes:

    - :code:`chat_id`
    - :code:`message_id`
    - :code:`business_connection_id`

    Use this method to edit text, rich and `game <https://core.telegram.org/bots/api#games>`_ messages. On success, if the edited message is not an inline message, the edited :class:`aiogram.types.message.Message` is returned, otherwise :code:`True` is returned. Note that business messages that were not sent by the bot and do not contain an inline keyboard can only be edited within **48 hours** from the time they were sent.

    Source: https://core.telegram.org/bots/api#editmessagetext

    :param text: New text of the message, 1-4096 characters after entity parsing; required if *rich_message* isn't specified
    :param inline_message_id: Required if *chat_id* and *message_id* are not specified. Identifier of the inline message
    :param parse_mode: Mode for parsing entities in the message text. See `formatting options <https://core.telegram.org/bots/api#formatting-options>`_ for more details
    :param entities: A JSON-serialized list of special entities that appear in message text, which can be specified instead of *parse_mode*
    :param link_preview_options: Link preview generation options for the message
    :param reply_markup: A JSON-serialized object for an `inline keyboard <https://core.telegram.org/bots/features#inline-keyboards>`_
    :param rich_message: New rich content of the message; required if *text* isn't specified. Direct upload of new files and explicit upload of files by a URL isn't supported when an inline message is edited
    :param disable_web_page_preview: Disables link previews for links in this message
    :return: instance of method :class:`aiogram.methods.edit_message_text.EditMessageText`
    """
    # DO NOT EDIT MANUALLY!!!
    # This method was auto-generated via `butcher`

    from aiogram.methods import EditMessageText

    assert self.chat is not None, (
        "This method can be used only if chat is present in the message."
    )

    if isRich(text):
        html_text, media = prepareRichMessage(text)
        rich_message = InputRichMessage(html=html_text, media=media)

    return EditMessageText(
        chat_id=self.chat.id,
        message_id=self.message_id,
        business_connection_id=self.business_connection_id,
        text=text if rich_message == None else None,
        inline_message_id=inline_message_id,
        parse_mode=parse_mode,
        entities=entities,
        link_preview_options=link_preview_options,
        reply_markup=reply_markup,
        rich_message=rich_message,
        disable_web_page_preview=disable_web_page_preview,
        **kwargs,
    ).as_(self._bot)

async def _edit_message_text(
    self,
    text: str | None = None,
    business_connection_id: str | None = None,
    chat_id: ChatIdUnion | None = None,
    message_id: int | None = None,
    inline_message_id: str | None = None,
    parse_mode: str | Default | None = Default("parse_mode"),
    entities: list[MessageEntity] | None = None,
    link_preview_options: LinkPreviewOptions | Default | None = Default("link_preview"),
    reply_markup: InlineKeyboardMarkup | None = None,
    rich_message: InputRichMessage | None = None,
    disable_web_page_preview: bool | Default | None = Default("link_preview_is_disabled"),
    request_timeout: int | None = None,
) -> Message | bool:
    """
    Use this method to edit text, rich and `game <https://core.telegram.org/bots/api#games>`_ messages. On success, if the edited message is not an inline message, the edited :class:`aiogram.types.message.Message` is returned, otherwise :code:`True` is returned. Note that business messages that were not sent by the bot and do not contain an inline keyboard can only be edited within **48 hours** from the time they were sent.

    Source: https://core.telegram.org/bots/api#editmessagetext

    :param text: New text of the message, 1-4096 characters after entity parsing; required if *rich_message* isn't specified
    :param business_connection_id: Unique identifier of the business connection on behalf of which the message to be edited was sent
    :param chat_id: Required if *inline_message_id* is not specified. Unique identifier for the target chat or username of the target bot, supergroup, or channel in the format :code:`@username`.
    :param message_id: Required if *inline_message_id* is not specified. Identifier of the message to edit.
    :param inline_message_id: Required if *chat_id* and *message_id* are not specified. Identifier of the inline message.
    :param parse_mode: Mode for parsing entities in the message text. See `formatting options <https://core.telegram.org/bots/api#formatting-options>`_ for more details.
    :param entities: A JSON-serialized list of special entities that appear in message text, which can be specified instead of *parse_mode*
    :param link_preview_options: Link preview generation options for the message
    :param reply_markup: A JSON-serialized object for an `inline keyboard <https://core.telegram.org/bots/features#inline-keyboards>`_
    :param rich_message: New rich content of the message; required if *text* isn't specified. Direct upload of new files and explicit upload of files by a URL isn't supported when an inline message is edited.
    :param disable_web_page_preview: Disables link previews for links in this message
    :param request_timeout: Request timeout
    :return: Note that business messages that were not sent by the bot and do not contain an inline keyboard can only be edited within **48 hours** from the time they were sent.
    """

    if isRich(text):
        html_text, media = prepareRichMessage(text)
        rich_message = InputRichMessage(html=html_text, media=media)
    
    call = EditMessageText(
        text=text if rich_message == None else None,
        business_connection_id=business_connection_id,
        chat_id=chat_id,
        message_id=message_id,
        inline_message_id=inline_message_id,
        parse_mode=parse_mode,
        entities=entities,
        link_preview_options=link_preview_options,
        reply_markup=reply_markup,
        rich_message=rich_message,
        disable_web_page_preview=disable_web_page_preview,
    )
    return await self(call, request_timeout=request_timeout)

def init():
    Message.reply = _reply
    Message.html_text = property(_html_text)
    Message.edit_text = _edit_text
    Bot.send_message = _send_message
    Bot.edit_message_text = _edit_message_text