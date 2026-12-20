from aiogram.types import (
    RichBlockAnchor,
    RichBlock, 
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
    RichBlockListItem,
    RichBlockMap,
    RichBlockMathematicalExpression,
    RichBlockParagraph,
    RichBlockPhoto,
    RichBlockPreformatted,
    RichBlockPullQuotation,
    RichBlockSectionHeading,
    RichBlockSlideshow,
    RichBlockTable,
    RichBlockTableCell,
    RichBlockThinking,
    RichBlockUnion,
    RichBlockVideo,
    RichBlockVoiceNote,
    RichMessage,
    RichMessageButton,
    RichText,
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
    RichTextUnion,
    RichTextUrl
)
from aiogram import html

blockTags = {
    "RichTextBold": ["<b>", "</b>"],
    "RichTextSpoiler": ["<tg-spoiler>", "</tg-spoiler>"],
    "RichTextItalic": ["<i>", "</i>"],
    "RichTextStrikethrough": ["<s>", "</s>"],
    "RichTextUnderline": ["<u>", "</u>"],
    "RichTextMarked": ["<mark>", "</mark>"],
    "RichTextSubscript": ["<sub>", "</sub>"],
    "RichTextSuperscript": ["<sup>", "</sup>"],
    "RichTextCode": ["<code>", "</code>"],
    "RichTextUrl": ["<a href='{link}'>", "</a>"],
    "RichTextCustomEmoji": ["<tg-emoji emoji-id='{emoji_id}'>{alternative_text}", "</tg-emoji>"],
    "RichTextMathematicalExpression": ["<tg-math>", "</tg-math>"]
}

def richToHtml(richMessage: RichMessage) -> str | None:
    if richMessage.blocks == []: return None

    result = []
    for block in richMessage.blocks:
        match block:
            case RichBlockParagraph():
                result.append(encodeParagraph(block.text))
            case RichBlockDetails():
                pass

def encodePhoto(block: RichBlockPhoto) -> str | None:
    return ("<figure>" if block.caption is not None else "") + f"<img src='tg://photo?id={block.photo[-1].file_id}'{' tg-spoiler' if block.has_spoiler else ''}>" + (encodeBlockCaption(block.caption) if block.caption is not None else "") + ("</figure>" if block.caption is not None else "")

def encodeVideo(block: RichBlockVideo) -> str | None:
    return ("<figure>" if block.caption is not None else "") + f"<video src='tg://video?id={block.video.file_id}'{' tg-spoiler' if block.has_spoiler else ''}></video>" + (encodeBlockCaption(block.caption) if block.caption is not None else "") + ("</figure>" if block.caption is not None else "")

def encodeAudio(block: RichBlockAudio) -> str | None:
    return ("<figure>" if block.caption is not None else "") + f"<audio src='tg://audio?id={block.audio.file_id}'></audio>" + (encodeBlockCaption(block.caption) if block.caption is not None else "") + ("</figure>" if block.caption is not None else "")

def encodeDocument(block: RichBlockDocument) -> str | None:
    return ("<figure>" if block.caption is not None else "") + f"<tg-document src='tg://document?id={block.document.file_id}'></tg-document>" + (encodeBlockCaption(block.caption) if block.caption is not None else "") + ("</figure>" if block.caption is not None else "")

def encodeVoiceNote(block: RichBlockVoiceNote) -> str | None:
    return ("<figure>" if block.caption is not None else "") + f"<audio src='tg://audio?id={block.voice_note.file_id}'></audio>" + (encodeBlockCaption(block.caption) if block.caption is not None else "") + ("</figure>" if block.caption is not None else "")

def encodeAnimation(block: RichBlockAnimation) -> str | None:
    return ("<figure>" if block.caption is not None else "") + f"<video src='tg://video?id={block.animation.file_id}'{' tg-spoiler' if block.has_spoiler else ''}></video>" + (encodeBlockCaption(block.caption) if block.caption is not None else "") + ("</figure>" if block.caption is not None else "")

def encodeMap(block: RichBlockMap) -> str | None:
    return ("<figure>" if block.caption is not None else "") + f"<tg-map lat='{block.location.latitude}' long='{block.location.longitude}' zoom='{block.zoom}'/>" + (encodeBlockCaption(block.caption) if block.caption is not None else "") + ("</figure>" if block.caption is not None else "")

def encodeBlockCaption(block: RichBlockCaption | None) -> str | None:
    if block is None: return ""
    return "<figcaption>" + encodeParagraph(block.text) + (("<cite>" + encodeParagraph(block.credit) + "</cite>") if block.credit is not None else '') + "</figcaption>"

def encodeButtons(buttons: list[RichMessageButton]) -> str | None:
    buttonsList = []  

    for button in buttons:
        buttonType = "url" if button.url is not None else "callback_data" if button.callback_data is not None else "web_app" if button.web_app is not None else "login_url" if button.login_url is not None else "switch_inline_query" if button.switch_inline_query is not None else "switch_inline_query_current_chat" if button.switch_inline_query_current_chat is not None else "switch_inline_query_chosen_chat" if button.switch_inline_query_chosen_chat is not None else "copy_text" if button.copy_text is not None else "disabled"
        match buttonType:
            case "url":
                buttonsList.append(f"<tg-button type='{buttonType}' url='{button.url}'{f' style=\'{button.style}\'' if button.style is not None else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "callback_data":
                buttonsList.append(f"<tg-button type='{buttonType}' data='{button.callback_data}'{f' style=\'{button.style}\'' if button.style is not None else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "web_app":
                buttonsList.append(f"<tg-button type='{buttonType}' url='{button.web_app.url}'{f' style=\'{button.style}\'' if button.style is not None else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "login_url":
                buttonsList.append(f"<tg-button type='{buttonType}' url='{button.login_url.url}'{f' style=\'{button.style}\'' if button.style is not None else ''}{f' forward-text=\'{button.login_url.forward_text}\'' if button.login_url.forward_text is not None else ''}{' request-write-access' if (button.login_url.request_write_access is not None and button.login_url.request_write_access == True) else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "switch_inline_query":
                buttonsList.append(f"<tg-button type='{buttonType}'{f' query=\'{button.switch_inline_query}\'' if button.switch_inline_query is not None else ''}{f' style=\'{button.style}\'' if button.style is not None else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "switch_inline_query_current_chat":
                buttonsList.append(f"<tg-button type='{buttonType}'{f' query=\'{button.switch_inline_query_current_chat}\'' if button.switch_inline_query_current_chat is not None else ''}{f' style=\'{button.style}\'' if button.style is not None else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "switch_inline_query_chosen_chat":
                buttonsList.append(f"<tg-button type='{buttonType}'{f' query=\'{button.switch_inline_query_chosen_chat.query}\'' if button.switch_inline_query_chosen_chat.query is not None else ''}{f' style=\'{button.style}\'' if button.style is not None else ''}{' allow-user-chats' if (button.switch_inline_query_chosen_chat.allow_user_chats is not None and button.switch_inline_query_chosen_chat.allow_user_chats == True) else ''}{' allow-bot-chats' if (button.switch_inline_query_chosen_chat.allow_bot_chats is not None and button.switch_inline_query_chosen_chat.allow_bot_chats == True) else ''}{' allow-group-chats' if (button.switch_inline_query_chosen_chat.allow_group_chats is not None and button.switch_inline_query_chosen_chat.allow_group_chats == True) else ''}{' allow-channel-chats' if (button.switch_inline_query_chosen_chat.allow_channel_chats is not None and button.switch_inline_query_chosen_chat.allow_channel_chats == True) else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "copy_text":
                buttonsList.append(f"<tg-button type='{buttonType}' text='{button.copy_text.text}'{f' style=\'{button.style}\'' if button.style is not None else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case "disabled":
                buttonsList.append(f"<tg-button type='{buttonType}'{f' style=\'{button.style}\'' if button.style is not None else ''}>" + encodeParagraph(button.text) + "</tg-button>")
            case _:
                pass
    return "\n".join(buttonsList)

def encodeBlocks(blocks) -> str:
    result = []
    for block in blocks:
        match block:
            case RichBlockParagraph():
                result.append("<p>" + encodeParagraph(block.text) + "</p>")
            case RichBlockDetails():
                result.append(f"<details{' open' if block.is_open else ''}>" + "<summary>" + encodeParagraph(block.summary) + "</summary>" + encodeBlocks(block.blocks) + "</details>")
            case RichBlockSectionHeading():
                result.append(f"<h{block.size}>" + encodeParagraph(block.text) + f"</h{block.size}>")
            case RichBlockDivider():
                result.append("<hr/>")
            case RichBlockBlockQuotation():
                result.append(f"<blockquote>" + encodeBlocks(block.blocks) + ("" if block.credit is None else ("<cite>" + encodeParagraph(block.credit) + "</cite>")) + "</blockquote>")
            case RichBlockPullQuotation():
                result.append(f"<aside>" + encodeParagraph(block.text) + ("" if block.credit is None else ("<cite>" + encodeParagraph(block.credit) + "</cite>")) + "</aside>")
            case RichBlockExpandableBlockQuotation():
                result.append(f"<blockquote expandable>" + encodeBlocks(block.blocks) + ("" if block.credit is None else ("<cite>" + encodeParagraph(block.credit) + "</cite>")) + "</blockquote>")
            case RichBlockMathematicalExpression():
                result.append("<tg-math-block>" + block.expression + "</tg-math-block>")
            case RichBlockTable():
                cellRows = []
                for row in block.cells:
                    cells = []
                    for cell in row:
                        cells.append(f"<t{'d' if not cell.is_header else 'h'}{f' colspan=\'{cell.colspan}\'' if cell.colspan is not None else ''}{f' rowspan=\'{cell.rowspan}\'' if cell.rowspan is not None else ''}{f' valign=\'{cell.valign}\'' if cell.valign is not None else ''}{f' align=\'{cell.align}\'' if cell.align is not None else ''}>" + encodeParagraph(cell.text) + f"</t{'d' if not cell.is_header else 'h'}>")
                    cellRows.append("<tr>" + " ".join(cells) + "</tr>")
                result.append(f"<table{' compact' if block.is_compact else ''}{' bordered' if block.is_bordered else ''}{' striped' if block.is_striped else ''}>\n" + "\n".join(cellRows) + "</table>")
            case RichBlockAnchor():
                result.append(f"<a name='{block.name}'></a>")
            case RichBlockList():
                listType, typeEdited = None, False
                items = []
                for sourceItem in block.items:
                    if not typeEdited:
                        listType = "ol" if sourceItem.type is not None else "ul"
                        typeEdited = True
                    items.append("<li>" + (f"<input type='checkbox'{' checked' if sourceItem.is_checked else ''}>" if sourceItem.has_checkbox else '') + encodeBlocks(sourceItem.blocks) + "</li>")
                result.append(f"<{listType}>" + "\n".join(items) + f"</{listType}>")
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
                result.append("<footer>" + encodeParagraph(block.text) + "</footer>")
            case RichBlockMap():
                result.append(encodeMap(block))
            case RichBlockThinking():
                result.append("<tg-thinking>" + encodeParagraph(block.text) + "</tg-thinking>")
            case RichBlockPreformatted():
                result.append("<pre>" + (f"<code class='{block.language}'>" if block.language else "") + encodeParagraph(block.text) + ("</code>" if block.language else "") + "</pre>")
            case RichBlockCollage():
                result.append("<tg-collage>" + encodeBlocks(block.blocks) + encodeBlockCaption(block.caption) + "</tg-collage>")
            case RichBlockSlideshow():
                result.append("<tg-slideshow>" + encodeBlocks(block.blocks) + encodeBlockCaption(block.caption) + "</tg-slideshow>")
            case RichBlockButtons():
                result.append(f"<tg-button-row{f' align=\'{block.align}\'' if block.align is not None else ''}>" + encodeButtons(RichBlockButtons.buttons) + "</tg-button-row>")
            case _:
                pass
    return "\n".join(result)

def encodeParagraph(blocks) -> str | None:
    if not isinstance(blocks, list): blocks = [blocks]
    blocks = blocks
 
    result = []

    for block in blocks:
        localResult = "{text}"

        stopEncoding = False
        currentBlock = block
        while not stopEncoding:
            match currentBlock:
                case RichTextBold():
                    localResult = localResult.replace("{text}", f"<b>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</b>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextBankCardNumber():
                    localResult = localResult.replace("{text}", html.quote(currentBlock.bank_card_number))
                    stopEncoding = True
                case RichTextBotCommand():
                    localResult = localResult.replace("{text}", html.quote(currentBlock.bot_command))
                    stopEncoding = True
                case RichTextCashtag():
                    localResult = localResult.replace("{text}", html.quote(currentBlock.cashtag))
                    stopEncoding = True
                case RichTextCode():
                    localResult = localResult.replace("{text}", f"<code>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</code>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextCustomEmoji():
                    localResult = localResult.replace("{text}", f"<tg-emoji emoji-id='{currentBlock.custom_emoji_id}'>{currentBlock.alternative_text}</tg-emoji>")
                    stopEncoding = True
                case RichTextDateTime():
                    localResult = localResult.replace("{text}", f"<tg-time unix='{currentBlock.unix_time}' format='wDT'>{currentBlock.date_time_format}</tg-time>")
                    stopEncoding = True
                case RichTextEmailAddress():
                    localResult = localResult.replace("{text}", html.quote(currentBlock.email_address))
                    stopEncoding = True
                case RichTextHashtag():
                    localResult = localResult.replace("{text}", "#" + html.quote(currentBlock.hashtag))
                    stopEncoding = True
                case RichTextItalic():
                    localResult = localResult.replace("{text}", f"<i>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</i>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextMarked():
                    localResult = localResult.replace("{text}", f"<mark>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</mark>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextMathematicalExpression():
                    localResult = localResult.replace("{text}", "<tg-math>" + currentBlock.expression + "</tg-math>")
                    stopEncoding = True
                case RichTextMention():
                    localResult = localResult.replace("{text}", currentBlock.username)
                    stopEncoding = True
                case RichTextPhoneNumber():
                    localResult = localResult.replace("{text}", currentBlock.phone_number)
                    stopEncoding = True
                case RichTextReference():
                    localResult = localResult.replace("{text}", f"<tg-reference name='{currentBlock.name}'>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</tg-reference>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextReferenceLink():
                    localResult = localResult.replace("{text}", f"<a href='#{currentBlock.reference_name}'>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</a>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextSpoiler():
                    localResult = localResult.replace("{text}", f"<tg-spoiler>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</tg-spoiler>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextStrikethrough():
                    localResult = localResult.replace("{text}", f"<s>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</s>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextSubscript():
                    localResult = localResult.replace("{text}", f"<sub>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</sub>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextSuperscript():
                    localResult = localResult.replace("{text}", f"<sup>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</sup>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextTextMention():
                    localResult = localResult.replace("{text}", f"<a href='tg://user?id={currentBlock.user.id}'>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</a>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextTonAddress():
                    localResult = localResult.replace("{text}", currentBlock.address)
                    stopEncoding = True
                case RichTextUnderline():
                    localResult = localResult.replace("{text}", f"<u>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</u>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextAnchor():
                    localResult = localResult.replace("{text}", f"<a name='{currentBlock.name}'></a>")
                    stopEncoding = True
                case RichTextAnchorLink():
                    localResult = localResult.replace("{text}", f"<a href='#{currentBlock.anchor_name}'>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</a>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextUrl():
                    localResult = localResult.replace("{text}", f"<a href='{currentBlock.url}'>{html.quote(currentBlock.text) if isinstance(currentBlock.text, str) else '{text}'}</a>")
                    if isinstance(currentBlock.text, str): 
                        currentBlock = currentBlock.text
                        stopEncoding = True
                    else: currentBlock = currentBlock.text
                case RichTextButton():
                    localResult = localResult.replace("{text}", encodeButtons([currentBlock.button]))
                    stopEncoding = True
                case str():
                    localResult = localResult.replace("{text}", html.quote(currentBlock))
                    stopEncoding = True
                case _:
                    stopEncoding = True
        result.append(localResult)
    return "".join(result)