"""مولّد تلقائياً — مكتبة h2 لـ APL.

بروتوكول HTTP/2.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية h2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

H2_FUNCS = {
    "إتش_تو_إعداد_H_2_كونفيجوراتيون": "h2.config.H2Configuration",
    "إتش_تو_إعداد_اوتبوت_لوجير": "h2.config.OutputLogger",
    "إتش_تو_إعداد_اوتبوت_لوجير_تراك": "h2.config.OutputLogger.trace",
    "إتش_تو_إعداد_اوتبوت_لوجير_ديبوج": "h2.config.OutputLogger.debug",
    "إتش_تو_إعداد_دومي_لوجير": "h2.config.DummyLogger",
    "إتش_تو_إعداد_دومي_لوجير_تراك": "h2.config.DummyLogger.trace",
    "إتش_تو_إعداد_دومي_لوجير_ديبوج": "h2.config.DummyLogger.debug",
    "إتش_تو_تدفق_H_2_تدفق": "h2.stream.H2Stream",
    "إتش_تو_تدفق_H_2_تدفق_ادفيرتيس_التيرناتيف_سيرفيك": "h2.stream.H2Stream.advertise_alternative_service",
    "إتش_تو_تدفق_H_2_تدفق_اكنوليدج_ريسيفيد_بيانات": "h2.stream.H2Stream.acknowledge_received_data",
    "إتش_تو_تدفق_H_2_تدفق_بوش_تدفق_ين_باند": "h2.stream.H2Stream.push_stream_in_band",
    "إتش_تو_تدفق_H_2_تدفق_تدفق_ريسيت": "h2.stream.H2Stream.stream_reset",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين": "h2.stream.H2StreamStateMachine",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_بروسيس_ينبوت": "h2.stream.H2StreamStateMachine.process_input",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_بيانات_ريسيفيد": "h2.stream.H2StreamStateMachine.data_received",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_تدفق_ريسيت": "h2.stream.H2StreamStateMachine.stream_reset",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_تدفق_هالف_كلوسيد": "h2.stream.H2StreamStateMachine.stream_half_closed",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_تدفق_ينديد": "h2.stream.H2StreamStateMachine.stream_ended",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريسبونس_ريسيفيد": "h2.stream.H2StreamStateMachine.response_received",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريسبونس_سينت": "h2.stream.H2StreamStateMachine.response_sent",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريسيت_تدفق_عند_خطأ": "h2.stream.H2StreamStateMachine.reset_stream_on_error",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_الت_سفك": "h2.stream.H2StreamStateMachine.recv_alt_svc",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_بوش_بروميس": "h2.stream.H2StreamStateMachine.recv_push_promise",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_بوش_عند_كلوسيد_تدفق": "h2.stream.H2StreamStateMachine.recv_push_on_closed_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_جديد_بوشيد_تدفق": "h2.stream.H2StreamStateMachine.recv_new_pushed_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_عند_كلوسيد_تدفق": "h2.stream.H2StreamStateMachine.recv_on_closed_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_ينفورماتيونال_ريسبونس": "h2.stream.H2StreamStateMachine.recv_informational_response",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكويست_ريسيفيد": "h2.stream.H2StreamStateMachine.request_received",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكويست_سينت": "h2.stream.H2StreamStateMachine.request_sent",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_الت_سفك": "h2.stream.H2StreamStateMachine.send_alt_svc",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_بوش_بروميس": "h2.stream.H2StreamStateMachine.send_push_promise",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_بوش_عند_كلوسيد_تدفق": "h2.stream.H2StreamStateMachine.send_push_on_closed_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_جديد_بوشيد_تدفق": "h2.stream.H2StreamStateMachine.send_new_pushed_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_ريسيت_تدفق": "h2.stream.H2StreamStateMachine.send_reset_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_عند_كلوسيد_تدفق": "h2.stream.H2StreamStateMachine.send_on_closed_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_نهاية_تدفق": "h2.stream.H2StreamStateMachine.send_end_stream",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_ينفورماتيونال_ريسبونس": "h2.stream.H2StreamStateMachine.send_informational_response",
    "إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_نافذة_وبداتيد": "h2.stream.H2StreamStateMachine.window_updated",
    "إتش_تو_تدفق_H_2_تدفق_ريسيت_تدفق": "h2.stream.H2Stream.reset_stream",
    "إتش_تو_تدفق_H_2_تدفق_ريسيف_الت_سفك": "h2.stream.H2Stream.receive_alt_svc",
    "إتش_تو_تدفق_H_2_تدفق_ريسيف_بوش_بروميس_ين_باند": "h2.stream.H2Stream.receive_push_promise_in_band",
    "إتش_تو_تدفق_H_2_تدفق_ريسيف_بيانات": "h2.stream.H2Stream.receive_data",
    "إتش_تو_تدفق_H_2_تدفق_ريسيف_كونتينواتيون": "h2.stream.H2Stream.receive_continuation",
    "إتش_تو_تدفق_H_2_تدفق_ريسيف_نافذة_حدّث": "h2.stream.H2Stream.receive_window_update",
    "إتش_تو_تدفق_H_2_تدفق_ريسيف_هيديرس": "h2.stream.H2Stream.receive_headers",
    "إتش_تو_تدفق_H_2_تدفق_ريموتيلي_بوشيد": "h2.stream.H2Stream.remotely_pushed",
    "إتش_تو_تدفق_H_2_تدفق_سيند_بيانات": "h2.stream.H2Stream.send_data",
    "إتش_تو_تدفق_H_2_تدفق_سيند_هيديرس": "h2.stream.H2Stream.send_headers",
    "إتش_تو_تدفق_H_2_تدفق_لوكالي_بوشيد": "h2.stream.H2Stream.locally_pushed",
    "إتش_تو_تدفق_H_2_تدفق_نهاية_تدفق": "h2.stream.H2Stream.end_stream",
    "إتش_تو_تدفق_H_2_تدفق_وبجراد": "h2.stream.H2Stream.upgrade",
    "إتش_تو_تدفق_H_2_تدفق_ينكريس_فلو_كونترول_نافذة": "h2.stream.H2Stream.increase_flow_control_window",
    "إتش_تو_تدفق_تدفق_حالة": "h2.stream.StreamState",
    "إتش_تو_تدفق_تدفق_كلوسيد_حسب": "h2.stream.StreamClosedBy",
    "إتش_تو_تدفق_تدفق_ينبوتس": "h2.stream.StreamInputs",
    "إتش_تو_سيتينجس_تشانجيد_سيتينج": "h2.settings.ChangedSetting",
    "إتش_تو_سيتينجس_سيتينج_كوديس": "h2.settings.SettingCodes",
    "إتش_تو_سيتينجس_سيتينجس": "h2.settings.Settings",
    "إتش_تو_سيتينجس_سيتينجس_اكنوليدج": "h2.settings.Settings.acknowledge",
    "إتش_تو_سيتينجس_سيتينجس_فاليدات_ريسيفيد_سيتينج": "h2.settings.Settings.validate_received_setting",
    "إتش_تو_فرام_بوفير_فرام_بوفير": "h2.frame_buffer.FrameBuffer",
    "إتش_تو_فرام_بوفير_فرام_بوفير_أضف_بيانات": "h2.frame_buffer.FrameBuffer.add_data",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون": "h2.connection.H2Connection",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_أغلق_كونيكتيون": "h2.connection.H2Connection.close_connection",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_ادفيرتيس_التيرناتيف_سيرفيك": "h2.connection.H2Connection.advertise_alternative_service",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_اكنوليدج_ريسيفيد_بيانات": "h2.connection.H2Connection.acknowledge_received_data",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_امسح_اوتباوند_بيانات_بوفير": "h2.connection.H2Connection.clear_outbound_data_buffer",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_بريوريتيز": "h2.connection.H2Connection.prioritize",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_بوش_تدفق": "h2.connection.H2Connection.push_stream",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_بيانات_إلى_سيند": "h2.connection.H2Connection.data_to_send",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_بينج": "h2.connection.H2Connection.ping",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_جلب_التالي_افيلابل_تدفق_يد": "h2.connection.H2Connection.get_next_available_stream_id",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_حالة_ماتشين": "h2.connection.H2ConnectionStateMachine",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_حالة_ماتشين_بروسيس_ينبوت": "h2.connection.H2ConnectionStateMachine.process_input",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_حدّث_سيتينجس": "h2.connection.H2Connection.update_settings",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_ريسيت_تدفق": "h2.connection.H2Connection.reset_stream",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_ريسيف_بيانات": "h2.connection.H2Connection.receive_data",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_ريموت_فلو_كونترول_نافذة": "h2.connection.H2Connection.remote_flow_control_window",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_سيند_بيانات": "h2.connection.H2Connection.send_data",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_سيند_هيديرس": "h2.connection.H2Connection.send_headers",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_لوكال_فلو_كونترول_نافذة": "h2.connection.H2Connection.local_flow_control_window",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_نهاية_تدفق": "h2.connection.H2Connection.end_stream",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_ينكريمينت_فلو_كونترول_نافذة": "h2.connection.H2Connection.increment_flow_control_window",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_ينيتيات_كونيكتيون": "h2.connection.H2Connection.initiate_connection",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_ينيتيات_وبجراد_كونيكتيون": "h2.connection.H2Connection.initiate_upgrade_connection",
    "إتش_تو_كونيكتيون_الويد_تدفق_I_دس": "h2.connection.AllowedStreamIDs",
    "إتش_تو_كونيكتيون_كونيكتيون_حالة": "h2.connection.ConnectionState",
    "إتش_تو_كونيكتيون_كونيكتيون_ينبوتس": "h2.connection.ConnectionInputs",
    "إتش_تو_نوافذ_نافذة_ماناجير": "h2.windows.WindowManager",
    "إتش_تو_نوافذ_نافذة_ماناجير_بروسيس_بايتات": "h2.windows.WindowManager.process_bytes",
    "إتش_تو_نوافذ_نافذة_ماناجير_نافذة_كونسوميد": "h2.windows.WindowManager.window_consumed",
    "إتش_تو_نوافذ_نافذة_ماناجير_نافذة_وبينيد": "h2.windows.WindowManager.window_opened",
    "إتش_تو_وتيليتيس_اوثوريتي_فروم_هيديرس": "h2.utilities.authority_from_headers",
    "إتش_تو_وتيليتيس_جوارد_ينكريمينت_نافذة": "h2.utilities.guard_increment_window",
    "إتش_تو_وتيليتيس_حجم_حد_قاموس": "h2.utilities.SizeLimitDict",
    "إتش_تو_وتيليتيس_فاليدات_اوتباوند_هيديرس": "h2.utilities.validate_outbound_headers",
    "إتش_تو_وتيليتيس_فاليدات_هيديرس": "h2.utilities.validate_headers",
    "إتش_تو_وتيليتيس_نورماليز_اوتباوند_هيديرس": "h2.utilities.normalize_outbound_headers",
    "إتش_تو_وتيليتيس_نورماليز_ينباوند_هيديرس": "h2.utilities.normalize_inbound_headers",
    "إتش_تو_وتيليتيس_هل_ينفورماتيونال_ريسبونس": "h2.utilities.is_informational_response",
    "إتش_تو_وتيليتيس_هيدير_فاليداتيون_أعلام": "h2.utilities.HeaderValidationFlags",
    "إتش_تو_وتيليتيس_وتف_8_ينكود_هيديرس": "h2.utilities.utf8_encode_headers",
    "إتش_تو_وتيليتيس_يكستراكت_ميثود_هيدير": "h2.utilities.extract_method_header",
    "إتش_تو_يرورس_خطأ_كوديس": "h2.errors.ErrorCodes",
    "إتش_تو_يفينتس_التيرناتيف_سيرفيك_افيلابل": "h2.events.AlternativeServiceAvailable",
    "إتش_تو_يفينتس_بريوريتي_وبداتيد": "h2.events.PriorityUpdated",
    "إتش_تو_يفينتس_بوشيد_تدفق_ريسيفيد": "h2.events.PushedStreamReceived",
    "إتش_تو_يفينتس_بيانات_ريسيفيد": "h2.events.DataReceived",
    "إتش_تو_يفينتس_بينج_اك_ريسيفيد": "h2.events.PingAckReceived",
    "إتش_تو_يفينتس_بينج_ريسيفيد": "h2.events.PingReceived",
    "إتش_تو_يفينتس_تدفق_ريسيت": "h2.events.StreamReset",
    "إتش_تو_يفينتس_تدفق_ينديد": "h2.events.StreamEnded",
    "إتش_تو_يفينتس_تريليرس_ريسيفيد": "h2.events.TrailersReceived",
    "إتش_تو_يفينتس_ريسبونس_ريسيفيد": "h2.events.ResponseReceived",
    "إتش_تو_يفينتس_ريكويست_ريسيفيد": "h2.events.RequestReceived",
    "إتش_تو_يفينتس_ريموت_سيتينجس_تشانجيد": "h2.events.RemoteSettingsChanged",
    "إتش_تو_يفينتس_ريموت_سيتينجس_تشانجيد_فروم_سيتينجس": "h2.events.RemoteSettingsChanged.from_settings",
    "إتش_تو_يفينتس_سيتينجس_اكنوليدجيد": "h2.events.SettingsAcknowledged",
    "إتش_تو_يفينتس_كونيكتيون_تيرميناتيد": "h2.events.ConnectionTerminated",
    "إتش_تو_يفينتس_نافذة_وبداتيد": "h2.events.WindowUpdated",
    "إتش_تو_يفينتس_ونكنون_فرام_ريسيفيد": "h2.events.UnknownFrameReceived",
    "إتش_تو_يفينتس_يفينت": "h2.events.Event",
    "إتش_تو_يفينتس_ينفورماتيونال_ريسبونس_ريسيفيد": "h2.events.InformationalResponseReceived",
    "إتش_تو_يكسيبتيونس_H_2_خطأ": "h2.exceptions.H2Error",
    "إتش_تو_يكسيبتيونس_RFC_1122_خطأ": "h2.exceptions.RFC1122Error",
    "إتش_تو_يكسيبتيونس_بروتوكول_خطأ": "h2.exceptions.ProtocolError",
    "إتش_تو_يكسيبتيونس_تدفق_ID_تو_لو_خطأ": "h2.exceptions.StreamIDTooLowError",
    "إتش_تو_يكسيبتيونس_تدفق_كلوسيد_خطأ": "h2.exceptions.StreamClosedError",
    "إتش_تو_يكسيبتيونس_تو_كثير_ستريمس_خطأ": "h2.exceptions.TooManyStreamsError",
    "إتش_تو_يكسيبتيونس_دينيال_من_سيرفيك_خطأ": "h2.exceptions.DenialOfServiceError",
    "إتش_تو_يكسيبتيونس_فرام_بيانات_ميسينج_خطأ": "h2.exceptions.FrameDataMissingError",
    "إتش_تو_يكسيبتيونس_فرام_تو_لارج_خطأ": "h2.exceptions.FrameTooLargeError",
    "إتش_تو_يكسيبتيونس_فلو_كونترول_خطأ": "h2.exceptions.FlowControlError",
    "إتش_تو_يكسيبتيونس_نو_افيلابل_تدفق_ID_خطأ": "h2.exceptions.NoAvailableStreamIDError",
    "إتش_تو_يكسيبتيونس_نو_سوتش_تدفق_خطأ": "h2.exceptions.NoSuchStreamError",
    "إتش_تو_يكسيبتيونس_ونسوبورتيد_فرام_خطأ": "h2.exceptions.UnsupportedFrameError",
    "إتش_تو_يكسيبتيونس_ينفاليد_بودي_طول_خطأ": "h2.exceptions.InvalidBodyLengthError",
    "إتش_تو_يكسيبتيونس_ينفاليد_سيتينجس_قيمة_خطأ": "h2.exceptions.InvalidSettingsValueError",
}

H2_CONSTS = {
    "إتش_تو_تدفق_TYPE_تشيكينج": "h2.stream.TYPE_CHECKING",
    "إتش_تو_تدفق_تدفق_حالة_HALF_كلوسيد_LOCAL": "h2.stream.StreamState.HALF_CLOSED_LOCAL",
    "إتش_تو_تدفق_تدفق_حالة_HALF_كلوسيد_ريموت": "h2.stream.StreamState.HALF_CLOSED_REMOTE",
    "إتش_تو_تدفق_تدفق_حالة_IDLE": "h2.stream.StreamState.IDLE",
    "إتش_تو_تدفق_تدفق_حالة_OPEN": "h2.stream.StreamState.OPEN",
    "إتش_تو_تدفق_تدفق_حالة_ريسيرفيد_LOCAL": "h2.stream.StreamState.RESERVED_LOCAL",
    "إتش_تو_تدفق_تدفق_حالة_ريسيرفيد_ريموت": "h2.stream.StreamState.RESERVED_REMOTE",
    "إتش_تو_تدفق_تدفق_حالة_كلوسيد": "h2.stream.StreamState.CLOSED",
    "إتش_تو_سيتينجس_سيتينج_كوديس_MAX_FRAME_SIZE": "h2.settings.SettingCodes.MAX_FRAME_SIZE",
    "إتش_تو_سيتينجس_سيتينج_كوديس_MAX_كونكورينت_ستريمس": "h2.settings.SettingCodes.MAX_CONCURRENT_STREAMS",
    "إتش_تو_سيتينجس_سيتينج_كوديس_MAX_هيدير_LIST_SIZE": "h2.settings.SettingCodes.MAX_HEADER_LIST_SIZE",
    "إتش_تو_سيتينجس_سيتينج_كوديس_هيدير_TABLE_SIZE": "h2.settings.SettingCodes.HEADER_TABLE_SIZE",
    "إتش_تو_سيتينجس_سيتينج_كوديس_ينابل_PUSH": "h2.settings.SettingCodes.ENABLE_PUSH",
    "إتش_تو_سيتينجس_سيتينج_كوديس_ينابل_كونيكت_بروتوكول": "h2.settings.SettingCodes.ENABLE_CONNECT_PROTOCOL",
    "إتش_تو_سيتينجس_سيتينج_كوديس_ينيتيال_نافذة_SIZE": "h2.settings.SettingCodes.INITIAL_WINDOW_SIZE",
    "إتش_تو_فرام_بوفير_TYPE_تشيكينج": "h2.frame_buffer.TYPE_CHECKING",
    "إتش_تو_فرام_بوفير_كونتينواتيون_باكلوج": "h2.frame_buffer.CONTINUATION_BACKLOG",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_MAX_كلوسيد_ستريمس": "h2.connection.H2Connection.MAX_CLOSED_STREAMS",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_MAX_نافذة_ينكريمينت": "h2.connection.H2Connection.MAX_WINDOW_INCREMENT",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_افتراضي_MAX_اوتباوند_FRAME_SIZE": "h2.connection.H2Connection.DEFAULT_MAX_OUTBOUND_FRAME_SIZE",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_افتراضي_MAX_هيدير_LIST_SIZE": "h2.connection.H2Connection.DEFAULT_MAX_HEADER_LIST_SIZE",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_افتراضي_MAX_ينباوند_FRAME_SIZE": "h2.connection.H2Connection.DEFAULT_MAX_INBOUND_FRAME_SIZE",
    "إتش_تو_كونيكتيون_H_2_كونيكتيون_هيغيست_الويد_تدفق_ID": "h2.connection.H2Connection.HIGHEST_ALLOWED_STREAM_ID",
    "إتش_تو_كونيكتيون_TYPE_تشيكينج": "h2.connection.TYPE_CHECKING",
    "إتش_تو_كونيكتيون_الويد_تدفق_I_دس_EVEN": "h2.connection.AllowedStreamIDs.EVEN",
    "إتش_تو_كونيكتيون_الويد_تدفق_I_دس_ODD": "h2.connection.AllowedStreamIDs.ODD",
    "إتش_تو_نوافذ_لارجيست_FLOW_كونترول_نافذة": "h2.windows.LARGEST_FLOW_CONTROL_WINDOW",
    "إتش_تو_وتيليتيس_SIGIL": "h2.utilities.SIGIL",
    "إتش_تو_وتيليتيس_TYPE_تشيكينج": "h2.utilities.TYPE_CHECKING",
    "إتش_تو_وتيليتيس_ينفورماتيونال_START": "h2.utilities.INFORMATIONAL_START",
    "إتش_تو_يرورس_خطأ_كوديس_FLOW_كونترول_ERROR": "h2.errors.ErrorCodes.FLOW_CONTROL_ERROR",
    "إتش_تو_يرورس_خطأ_كوديس_FRAME_SIZE_ERROR": "h2.errors.ErrorCodes.FRAME_SIZE_ERROR",
    "إتش_تو_يرورس_خطأ_كوديس_HTTP_1_1_ريكويريد": "h2.errors.ErrorCodes.HTTP_1_1_REQUIRED",
    "إتش_تو_يرورس_خطأ_كوديس_NO_ERROR": "h2.errors.ErrorCodes.NO_ERROR",
    "إتش_تو_يرورس_خطأ_كوديس_بروتوكول_ERROR": "h2.errors.ErrorCodes.PROTOCOL_ERROR",
    "إتش_تو_يرورس_خطأ_كوديس_تدفق_كلوسيد": "h2.errors.ErrorCodes.STREAM_CLOSED",
    "إتش_تو_يرورس_خطأ_كوديس_ريفوسيد_تدفق": "h2.errors.ErrorCodes.REFUSED_STREAM",
    "إتش_تو_يرورس_خطأ_كوديس_سيتينجس_مهلة": "h2.errors.ErrorCodes.SETTINGS_TIMEOUT",
    "إتش_تو_يرورس_خطأ_كوديس_كانسيل": "h2.errors.ErrorCodes.CANCEL",
    "إتش_تو_يرورس_خطأ_كوديس_كومبريسيون_ERROR": "h2.errors.ErrorCodes.COMPRESSION_ERROR",
    "إتش_تو_يرورس_خطأ_كوديس_كونيكت_ERROR": "h2.errors.ErrorCodes.CONNECT_ERROR",
    "إتش_تو_يرورس_خطأ_كوديس_يناديكوات_سيكوريتي": "h2.errors.ErrorCodes.INADEQUATE_SECURITY",
    "إتش_تو_يرورس_خطأ_كوديس_ينتيرنال_ERROR": "h2.errors.ErrorCodes.INTERNAL_ERROR",
    "إتش_تو_يرورس_خطأ_كوديس_ينهانك_YOUR_CALM": "h2.errors.ErrorCodes.ENHANCE_YOUR_CALM",
    "إتش_تو_يفينتس_TYPE_تشيكينج": "h2.events.TYPE_CHECKING",
}

IMPORT_MODULES = ['h2', 'h2.config', 'h2.connection', 'h2.errors', 'h2.events', 'h2.exceptions', 'h2.frame_buffer', 'h2.settings', 'h2.stream', 'h2.utilities', 'h2.windows']
IMPORT_CHECK = r"(?<![\w.])(?:h2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

H2_HELP = [
    "# h2 - بروتوكول HTTP/2",
]

_H2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _h2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in H2_CONSTS:
        return H2_CONSTS[word]
    if word in H2_FUNCS:
        return H2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def H2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _H2_TOKEN.sub(_h2_replace, text)
