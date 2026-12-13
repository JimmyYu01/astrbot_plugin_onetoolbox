import json

from astrbot.api import AstrBotConfig
from astrbot.api.event import AstrMessageEvent, filter
from astrbot.api.star import Context, Star, register


@register(
    "astrbot_plugin_onetoolbox",
    "JimmyYu01",
    "AstrBot 插件，提供在 OneBot v11 消息平台上的常用工具。",
    "1.0.8",
)
class MyPlugin(Star):
    def __init__(self, context: Context, config: AstrBotConfig):
        super().__init__(context)
        self.config = config

    async def initialize(self):
        """可选择实现异步的插件初始化方法，当实例化该插件类之后会自动调用该方法。"""

    @filter.llm_tool()
    async def get_self_info(self, event: AstrMessageEvent):
        """获取机器人自身的信息。"""
        if event.get_platform_name() == "aiocqhttp":
            from astrbot.core.platform.sources.aiocqhttp.aiocqhttp_message_event import (
                AiocqhttpMessageEvent,
            )

            assert isinstance(event, AiocqhttpMessageEvent)
            client = event.bot
            try:
                self_info = await client.get_login_info()
                return json.dumps(self_info, ensure_ascii=False)
            except Exception as e:  # noqa: BLE001
                return f"未获取成功 {e}"
        return "不支持当前消息平台"

    @filter.llm_tool()
    async def get_friend_list(self, event: AstrMessageEvent, page: float = 1):
        """获取已添加的好友列表。

        Args:
            page(number): 好友列表的页码，每页 50 个好友，页码应为正整数，如果留空则默认为 1 。"""
        if event.get_platform_name() == "aiocqhttp":
            from astrbot.core.platform.sources.aiocqhttp.aiocqhttp_message_event import (
                AiocqhttpMessageEvent,
            )

            assert isinstance(event, AiocqhttpMessageEvent)
            client = event.bot
            try:
                page = int(page) - 1
                friend_list = await client.get_friend_list()
                friend_list = [
                    friend_list[i : i + 50] for i in range(0, len(friend_list), 50)
                ]
                if not friend_list:
                    return "未获取成功 好友列表为空"
                elif page in range(len(friend_list)):
                    return json.dumps(friend_list[page], ensure_ascii=False)
                else:
                    return "未获取成功 页码超出范围"
            except Exception as e:  # noqa: BLE001
                return f"未获取成功 {e}"
        return "不支持当前消息平台"

    @filter.llm_tool()
    async def get_group_list(self, event: AstrMessageEvent, page: float = 1):
        """获取已加入的群组列表。

        Args:
            page(number): 群组列表的页码，每页 50 个群组，页码应为正整数，如果留空则默认为 1 。"""
        if event.get_platform_name() == "aiocqhttp":
            from astrbot.core.platform.sources.aiocqhttp.aiocqhttp_message_event import (
                AiocqhttpMessageEvent,
            )

            assert isinstance(event, AiocqhttpMessageEvent)
            client = event.bot
            try:
                page = int(page) - 1
                group_list = await client.get_group_list()
                group_list = [
                    group_list[i : i + 50] for i in range(0, len(group_list), 50)
                ]
                if not group_list:
                    return "未获取成功 群组列表为空"
                elif page in range(len(group_list)):
                    return json.dumps(group_list[page], ensure_ascii=False)
                else:
                    return "未获取成功 页码超出范围"
            except Exception as e:  # noqa: BLE001
                return f"未获取成功 {e}"
        return "不支持当前消息平台"

    @filter.llm_tool()
    async def get_group_member_list(
        self, event: AstrMessageEvent, group_id: str = "", page: float = 1
    ):
        """获取已加入的群组的成员列表。

        Args:
            group_id(string): 群组的 Group ID ，如果留空则默认为当前事件所在群组。
            page(number): 成员列表的页码，每页 50 个成员，页码应为正整数，如果留空则默认为 1 。"""
        if event.get_platform_name() == "aiocqhttp":
            from astrbot.core.platform.sources.aiocqhttp.aiocqhttp_message_event import (
                AiocqhttpMessageEvent,
            )

            assert isinstance(event, AiocqhttpMessageEvent)
            client = event.bot
            try:
                group_id = group_id.strip() or event.get_group_id()
                page = int(page) - 1
                group_list = await client.get_group_list()
                group_list = [str(group.get("group_id")) for group in group_list]
                if group_id not in group_list:
                    return "未获取成功 不允许获取未加入的群组的成员列表"
                group_member_list = await client.get_group_member_list(
                    group_id=int(group_id)
                )
                group_member_list = [
                    {
                        "user_id": group_member.get("user_id"),
                        "nickname": group_member.get("nickname"),
                        "card": group_member.get("card"),
                        "role": group_member.get("role"),
                    }
                    for group_member in group_member_list
                ]
                group_member_list = [
                    group_member_list[i : i + 50]
                    for i in range(0, len(group_member_list), 50)
                ]
                if not group_member_list:
                    return "未获取成功 成员列表为空"
                elif page in range(len(group_member_list)):
                    return json.dumps(group_member_list[page], ensure_ascii=False)
                else:
                    return "未获取成功 页码超出范围"
            except Exception as e:  # noqa: BLE001
                return f"未获取成功 {e}"
        return "不支持当前消息平台"

    @filter.llm_tool()
    async def get_group_member_info(
        self, event: AstrMessageEvent, group_id: str = "", user_id: str = ""
    ):
        """获取已加入的群组的成员信息。

        Args:
            group_id(string): 群组的 Group ID ，如果留空则默认为当前事件所在群组。
            user_id(string): 成员的 User ID ，如果留空则默认为当前事件发送成员。"""
        if event.get_platform_name() == "aiocqhttp":
            from astrbot.core.platform.sources.aiocqhttp.aiocqhttp_message_event import (
                AiocqhttpMessageEvent,
            )

            assert isinstance(event, AiocqhttpMessageEvent)
            client = event.bot
            try:
                group_id = group_id.strip() or event.get_group_id()
                user_id = user_id.strip() or event.get_sender_id()
                group_list = await client.get_group_list()
                group_list = [str(group.get("group_id")) for group in group_list]
                if group_id not in group_list:
                    return "未获取成功 不允许获取未加入的群组的成员信息"
                group_member_list = await client.get_group_member_list(
                    group_id=int(group_id)
                )
                group_member_list = [
                    str(group_member.get("user_id"))
                    for group_member in group_member_list
                ]
                if user_id not in group_member_list:
                    return "未获取成功 不允许获取已加入的群组中不存在的成员信息"
                group_member_info = await client.get_group_member_info(
                    group_id=int(group_id), user_id=int(user_id)
                )
                return json.dumps(group_member_info, ensure_ascii=False)
            except Exception as e:  # noqa: BLE001
                return f"未获取成功 {e}"
        return "不支持当前消息平台"

    '''
        @filter.llm_tool()
        async def send_poke():
            """"1"""
            pass

        @filter.llm_tool()
        async def reply_poke():
            """"1"""
            pass

        @filter.llm_tool()
        async def reply_emoji(self, event: AstrMessageEvent, emoji_id: str = "128077"):
            """给当前消息贴表情回应。"""
            if event.get_platform_name() == "aiocqhttp":
                from astrbot.core.platform.sources.aiocqhttp.aiocqhttp_message_event import (
                    AiocqhttpMessageEvent,
                )

                assert isinstance(event, AiocqhttpMessageEvent)
                client = event.bot
                try:
                    await client.call_action(
                        "set_msg_emoji_like",
                        message_id=int(event.message_obj.message_id),
                        emoji_id=str(emoji_id),
                        set=True,
                    )
                    return "已贴表情"
                except Exception as e:
                    return f"未获取成功 {e}"
            return "不支持当前消息平台"
    '''

    async def terminate(self):
        """可选择实现异步的插件销毁方法，当插件被卸载/停用时会调用。"""
