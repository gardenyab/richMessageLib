from html import escape as _html_escape

from aiogram import html
from aiogram.types import (
    Message,
    RichBlockAnchor,
    RichBlockAnimation,
    RichBlockAudio,
    RichBlockBlockQuotation,
    RichBlockButtons,
    RichBlockCaption,
    RichBlockCollage,
    RichBlockDetails,
    RichBlockDivider,
    RichBlockDocument,
    RichBlockExpandableBlockQuotation,
    RichBlockFooter,
    RichBlockList,
    RichBlockMap,
    RichBlockMathematicalExpression,
    RichBlockParagraph,
    RichBlockPhoto,
    RichBlockPreformatted,
    RichBlockPullQuotation,
    RichBlockSectionHeading,
    RichBlockSlideshow,
    RichBlockTable,
    RichBlockThinking,
    RichBlockVideo,
    RichBlockVoiceNote,
    RichMessage,
    RichMessageButton,
    RichTextAnchor,
    RichTextAnchorLink,
    RichTextBankCardNumber,
    RichTextBold,
    RichTextBotCommand,
    RichTextButton,
    RichTextCashtag,
    RichTextCode,
    RichTextCustomEmoji,
    RichTextDateTime,
    RichTextEmailAddress,
    RichTextHashtag,
    RichTextItalic,
    RichTextMarked,
    RichTextMathematicalExpression,
    RichTextMention,
    RichTextPhoneNumber,
    RichTextReference,
    RichTextReferenceLink,
    RichTextSpoiler,
    RichTextStrikethrough,
    RichTextSubscript,
    RichTextSuperscript,
    RichTextTextMention,
    RichTextTonAddress,
    RichTextUnderline,
    RichTextUrl,
)


def _attr(value: object) -> str:
    return _html_escape(str(value), quote=True)


def _wrap_figure(inner: str, caption: RichBlockCaption | None) -> str:
    if caption is None:
        return inner
    return f"<figure>{inner}{encodeBlockCaption(caption)}</figure>"


def richToHtml(richMessage: RichMessage | Message) -> str | None:
    if isinstance(richMessage, Message):
        richMessage = richMessage.rich_message
    if richMessage is None or richMessage.blocks == []:
        return None
    return encodeBlocks(richMessage.blocks)


def encodePhoto(block: RichBlockPhoto) -> str:
    spoiler = " tg-spoiler" if block.has_spoiler else ""
    return _wrap_figure(
        f"<img src='tg://photo?id={_attr(block.photo[-1].file_id)}'{spoiler}>",
        block.caption,
    )


def encodeVideo(block: RichBlockVideo) -> str:
    spoiler = " tg-spoiler" if block.has_spoiler else ""
    return _wrap_figure(
        f"<video src='tg://video?id={_attr(block.video.file_id)}'{spoiler}></video>",
        block.caption,
    )


def encodeAudio(block: RichBlockAudio) -> str:
    return _wrap_figure(
        f"<audio src='tg://audio?id={_attr(block.audio.file_id)}'></audio>",
        block.caption,
    )


def encodeDocument(block: RichBlockDocument) -> str:
    return _wrap_figure(
        f"<tg-document src='tg://document?id={_attr(block.document.file_id)}'></tg-document>",
        block.caption,
    )


def encodeVoiceNote(block: RichBlockVoiceNote) -> str:
    return _wrap_figure(
        f"<audio src='tg://audio?id={_attr(block.voice_note.file_id)}'></audio>",
        block.caption,
    )


def encodeAnimation(block: RichBlockAnimation) -> str:
    spoiler = " tg-spoiler" if block.has_spoiler else ""
    return _wrap_figure(
        f"<video src='tg://video?id={_attr(block.animation.file_id)}'{spoiler}></video>",
        block.caption,
    )


def encodeMap(block: RichBlockMap) -> str:
    return _wrap_figure(
        f"<tg-map lat='{_attr(block.location.latitude)}' long='{_attr(block.location.longitude)}' zoom='{_attr(block.zoom)}'/>",
        block.caption,
    )


def encodeBlockCaption(block: RichBlockCaption | None) -> str:
    if block is None:
        return ""
    credit = f"<cite>{encodeParagraph(block.credit)}</cite>" if block.credit is not None else ""
    return f"<figcaption>{encodeParagraph(block.text)}{credit}</figcaption>"


def encodeButtons(buttons: list[RichMessageButton]) -> str:
    buttonsList = []

    for button in buttons:
        style = f" style='{_attr(button.style)}'" if button.style is not None else ""
        label = encodeParagraph(button.text)

        if button.url is not None:
            attrs = f"type='url' url='{_attr(button.url)}'{style}"
        elif button.callback_data is not None:
            attrs = f"type='callback_data' data='{_attr(button.callback_data)}'{style}"
        elif button.web_app is not None:
            attrs = f"type='web_app' url='{_attr(button.web_app.url)}'{style}"
        elif button.login_url is not None:
            fwd = (
                f" forward-text='{_attr(button.login_url.forward_text)}'"
                if button.login_url.forward_text is not None
                else ""
            )
            write = " request-write-access" if button.login_url.request_write_access else ""
            attrs = f"type='login_url' url='{_attr(button.login_url.url)}'{style}{fwd}{write}"
        elif button.switch_inline_query is not None:
            attrs = f"type='switch_inline_query' query='{_attr(button.switch_inline_query)}'{style}"
        elif button.switch_inline_query_current_chat is not None:
            attrs = f"type='switch_inline_query_current_chat' query='{_attr(button.switch_inline_query_current_chat)}'{style}"
        elif button.switch_inline_query_chosen_chat is not None:
            chosen = button.switch_inline_query_chosen_chat
            query = f" query='{_attr(chosen.query)}'" if chosen.query is not None else ""
            flags = "".join(
                (
                    " allow-user-chats" if chosen.allow_user_chats else "",
                    " allow-bot-chats" if chosen.allow_bot_chats else "",
                    " allow-group-chats" if chosen.allow_group_chats else "",
                    " allow-channel-chats" if chosen.allow_channel_chats else "",
                )
            )
            attrs = f"type='switch_inline_query_chosen_chat'{query}{style}{flags}"
        elif button.copy_text is not None:
            attrs = f"type='copy_text' text='{_attr(button.copy_text.text)}'{style}"
        else:
            attrs = f"type='disabled'{style}"

        buttonsList.append(f"<tg-button {attrs}>{label}</tg-button>")

    return "\n".join(buttonsList) + "\n"


def encodeBlocks(blocks) -> str:
    result = []
    for block in blocks:
        match block:
            case RichBlockParagraph():
                result.append(f"<p>{encodeParagraph(block.text)}</p>")
            case RichBlockDetails():
                is_open = " open" if block.is_open else ""
                result.append(
                    f"<details{is_open}><summary>{encodeParagraph(block.summary)}</summary>{encodeBlocks(block.blocks)}</details>"
                )
            case RichBlockSectionHeading():
                result.append(f"<h{block.size}>{encodeParagraph(block.text)}</h{block.size}>")
            case RichBlockDivider():
                result.append("<hr/>")
            case RichBlockBlockQuotation():
                credit = (
                    f"<cite>{encodeParagraph(block.credit)}</cite>"
                    if block.credit is not None
                    else ""
                )
                result.append(f"<blockquote>{encodeBlocks(block.blocks)}{credit}</blockquote>")
            case RichBlockPullQuotation():
                credit = (
                    f"<cite>{encodeParagraph(block.credit)}</cite>"
                    if block.credit is not None
                    else ""
                )
                result.append(f"<aside>{encodeParagraph(block.text)}{credit}</aside>")
            case RichBlockExpandableBlockQuotation():
                credit = (
                    f"<cite>{encodeParagraph(block.credit)}</cite>"
                    if block.credit is not None
                    else ""
                )
                result.append(
                    f"<blockquote expandable>{encodeBlocks(block.blocks)}{credit}</blockquote>"
                )
            case RichBlockMathematicalExpression():
                result.append(f"<tg-math-block>{html.quote(block.expression)}</tg-math-block>")
            case RichBlockTable():
                cellRows = []
                for row in block.cells:
                    cells = []
                    for cell in row:
                        tag = "th" if cell.is_header else "td"
                        attrs = "".join(
                            (
                                f" colspan='{_attr(cell.colspan)}'" if cell.colspan is not None else "",
                                f" rowspan='{_attr(cell.rowspan)}'" if cell.rowspan is not None else "",
                                f" valign='{_attr(cell.valign)}'" if cell.valign is not None else "",
                                f" align='{_attr(cell.align)}'" if cell.align is not None else "",
                            )
                        )
                        cells.append(f"<{tag}{attrs}>{encodeParagraph(cell.text)}</{tag}>")
                    cellRows.append("<tr>" + " ".join(cells) + "</tr>")
                table_attrs = "".join(
                    (
                        " compact" if block.is_compact else "",
                        " bordered" if block.is_bordered else "",
                        " striped" if block.is_striped else "",
                    )
                )
                caption = (
                    f"<caption>{encodeParagraph(block.caption)}</caption>"
                    if block.caption is not None
                    else ""
                )
                result.append(
                    f"<table{table_attrs}>{caption}\n" + "\n".join(cellRows) + "\n" + "</table>"
                )
            case RichBlockAnchor():
                result.append(f"<a name='{_attr(block.name)}'></a>")
            case RichBlockList():
                if block.items:
                    first = block.items[0]
                    if first.type is not None:
                        list_tag = "ol"
                        list_attrs = f" type='{_attr(first.type)}'"
                        if first.value is not None and first.value != 1:
                            list_attrs += f" start='{_attr(first.value)}'"
                    else:
                        list_tag = "ul"
                        list_attrs = ""
                    items = []
                    for sourceItem in block.items:
                        li_attrs = (
                            f" value='{_attr(sourceItem.value)}'"
                            if list_tag == "ol" and sourceItem.value is not None
                            else ""
                        )
                        checkbox = (
                            f"<input type='checkbox'{' checked' if sourceItem.is_checked else ''}>"
                            if sourceItem.has_checkbox
                            else ""
                        )
                        items.append(
                            f"<li{li_attrs}>{checkbox}{encodeBlocks(sourceItem.blocks)}</li>"
                        )
                    result.append(
                        f"<{list_tag}{list_attrs}>" + "\n".join(items) + "\n" + f"</{list_tag}>"
                    )
            case RichBlockPhoto():
                result.append(encodePhoto(block))
            case RichBlockVideo():
                result.append(encodeVideo(block))
            case RichBlockAudio():
                result.append(encodeAudio(block))
            case RichBlockDocument():
                result.append(encodeDocument(block))
            case RichBlockVoiceNote():
                result.append(encodeVoiceNote(block))
            case RichBlockAnimation():
                result.append(encodeAnimation(block))
            case RichBlockFooter():
                result.append(f"<footer>{encodeParagraph(block.text)}</footer>")
            case RichBlockMap():
                result.append(encodeMap(block))
            case RichBlockThinking():
                result.append(f"<tg-thinking>{encodeParagraph(block.text)}</tg-thinking>")
            case RichBlockPreformatted():
                if block.language:
                    result.append(
                        f"<pre><code class='{_attr(block.language)}'>{encodeParagraph(block.text)}</code></pre>"
                    )
                else:
                    result.append(f"<pre>{encodeParagraph(block.text)}</pre>")
            case RichBlockCollage():
                result.append(
                    f"<tg-collage>{encodeBlocks(block.blocks)}{encodeBlockCaption(block.caption)}</tg-collage>"
                )
            case RichBlockSlideshow():
                result.append(
                    f"<tg-slideshow>{encodeBlocks(block.blocks)}{encodeBlockCaption(block.caption)}</tg-slideshow>"
                )
            case RichBlockButtons():
                align = f" align='{_attr(block.align)}'" if block.align is not None else ""
                result.append(
                    f"<tg-button-row{align}>{encodeButtons(block.buttons)}</tg-button-row>"
                )
            case _:
                pass
    return "\n".join(result)


def encodeParagraph(blocks) -> str:
    if blocks is None:
        return ""
    if not isinstance(blocks, list):
        blocks = [blocks]

    result = []
    for block in blocks:
        match block:
            case str():
                result.append(html.quote(block))
            case list():
                result.append(encodeParagraph(block))
            case RichTextBold():
                result.append(f"<b>{encodeParagraph(block.text)}</b>")
            case RichTextItalic():
                result.append(f"<i>{encodeParagraph(block.text)}</i>")
            case RichTextUnderline():
                result.append(f"<u>{encodeParagraph(block.text)}</u>")
            case RichTextStrikethrough():
                result.append(f"<s>{encodeParagraph(block.text)}</s>")
            case RichTextSpoiler():
                result.append(f"<tg-spoiler>{encodeParagraph(block.text)}</tg-spoiler>")
            case RichTextMarked():
                result.append(f"<mark>{encodeParagraph(block.text)}</mark>")
            case RichTextSubscript():
                result.append(f"<sub>{encodeParagraph(block.text)}</sub>")
            case RichTextSuperscript():
                result.append(f"<sup>{encodeParagraph(block.text)}</sup>")
            case RichTextCode():
                result.append(f"<code>{encodeParagraph(block.text)}</code>")
            case RichTextUrl():
                result.append(f"<a href='{_attr(block.url)}'>{encodeParagraph(block.text)}</a>")
            case RichTextAnchor():
                result.append(f"<a name='{_attr(block.name)}'></a>")
            case RichTextAnchorLink():
                result.append(
                    f"<a href='#{_attr(block.anchor_name)}'>{encodeParagraph(block.text)}</a>"
                )
            case RichTextReference():
                result.append(
                    f"<tg-reference name='{_attr(block.name)}'>{encodeParagraph(block.text)}</tg-reference>"
                )
            case RichTextReferenceLink():
                result.append(
                    f"<a href='#{_attr(block.reference_name)}'>{encodeParagraph(block.text)}</a>"
                )
            case RichTextTextMention():
                result.append(
                    f"<a href='tg://user?id={_attr(block.user.id)}'>{encodeParagraph(block.text)}</a>"
                )
            case RichTextCustomEmoji():
                result.append(
                    f"<tg-emoji emoji-id='{_attr(block.custom_emoji_id)}'>{html.quote(block.alternative_text)}</tg-emoji>"
                )
            case RichTextDateTime():
                result.append(
                    f"<tg-time unix='{_attr(block.unix_time)}' format='{_attr(block.date_time_format)}'>{encodeParagraph(block.text)}</tg-time>"
                )
            case RichTextMathematicalExpression():
                result.append(f"<tg-math>{html.quote(block.expression)}</tg-math>")
            case RichTextButton():
                result.append(encodeButtons([block.button]))
            case (
                RichTextBankCardNumber()
                | RichTextBotCommand()
                | RichTextCashtag()
                | RichTextEmailAddress()
                | RichTextHashtag()
                | RichTextMention()
                | RichTextPhoneNumber()
                | RichTextTonAddress()
            ):
                result.append(encodeParagraph(block.text))
            case _:
                pass
    return "".join(result)
