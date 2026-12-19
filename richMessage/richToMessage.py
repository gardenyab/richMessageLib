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
        if isinstance(block, RichBlockParagraph):
            result.append(encodeParagraph(block.text))

def formattingToHtml(block) -> str | None:
    if not isinstance(block, list): return None
    if len(block) == 0: return None

    result = []
    for blocktype in block:
        if isinstance(blocktype, RichTextBold):
            localResult = []
            result.append("<b>" + "</b>")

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
                    localResult = localResult.replace("{text}", currentBlock.expression)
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
                case str():
                    localResult = localResult.replace("{text}", html.quote(currentBlock))
                    stopEncoding = True
        result.append(localResult.replace("{text}", html.quote(currentBlock)))
    return "".join(result)