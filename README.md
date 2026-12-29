Last updated: 2026-12-02

# مكتبة h2 للغة APL

بروتوكول HTTP/2. كلمات عربية للغة APL تلف حزمة Python الحقيقية `h2`.

## التثبيت

```
عمار مكتبة تحميل h2
```

أو من داخل مشروعك:

```apl
استورد h2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `h2`، فلازم تكون متسطبة:

```
pip install h2
```

## الكلمات اللي بتضيفها

**183 عنصراً عربياً** (الدوال: 138، الثوابت: 45).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إتش_تو_إعداد_H_2_كونفيجوراتيون` | `h2.config.H2Configuration` | دالة |
| `إتش_تو_إعداد_اوتبوت_لوجير` | `h2.config.OutputLogger` | دالة |
| `إتش_تو_إعداد_اوتبوت_لوجير_تراك` | `h2.config.OutputLogger.trace` | دالة |
| `إتش_تو_إعداد_اوتبوت_لوجير_ديبوج` | `h2.config.OutputLogger.debug` | دالة |
| `إتش_تو_إعداد_دومي_لوجير` | `h2.config.DummyLogger` | دالة |
| `إتش_تو_إعداد_دومي_لوجير_تراك` | `h2.config.DummyLogger.trace` | دالة |
| `إتش_تو_إعداد_دومي_لوجير_ديبوج` | `h2.config.DummyLogger.debug` | دالة |
| `إتش_تو_تدفق_H_2_تدفق` | `h2.stream.H2Stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ادفيرتيس_التيرناتيف_سيرفيك` | `h2.stream.H2Stream.advertise_alternative_service` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_اكنوليدج_ريسيفيد_بيانات` | `h2.stream.H2Stream.acknowledge_received_data` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_بوش_تدفق_ين_باند` | `h2.stream.H2Stream.push_stream_in_band` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_تدفق_ريسيت` | `h2.stream.H2Stream.stream_reset` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين` | `h2.stream.H2StreamStateMachine` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_بروسيس_ينبوت` | `h2.stream.H2StreamStateMachine.process_input` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_بيانات_ريسيفيد` | `h2.stream.H2StreamStateMachine.data_received` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_تدفق_ريسيت` | `h2.stream.H2StreamStateMachine.stream_reset` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_تدفق_هالف_كلوسيد` | `h2.stream.H2StreamStateMachine.stream_half_closed` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_تدفق_ينديد` | `h2.stream.H2StreamStateMachine.stream_ended` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريسبونس_ريسيفيد` | `h2.stream.H2StreamStateMachine.response_received` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريسبونس_سينت` | `h2.stream.H2StreamStateMachine.response_sent` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريسيت_تدفق_عند_خطأ` | `h2.stream.H2StreamStateMachine.reset_stream_on_error` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_الت_سفك` | `h2.stream.H2StreamStateMachine.recv_alt_svc` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_بوش_بروميس` | `h2.stream.H2StreamStateMachine.recv_push_promise` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_بوش_عند_كلوسيد_تدفق` | `h2.stream.H2StreamStateMachine.recv_push_on_closed_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_جديد_بوشيد_تدفق` | `h2.stream.H2StreamStateMachine.recv_new_pushed_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_عند_كلوسيد_تدفق` | `h2.stream.H2StreamStateMachine.recv_on_closed_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكف_ينفورماتيونال_ريسبونس` | `h2.stream.H2StreamStateMachine.recv_informational_response` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكويست_ريسيفيد` | `h2.stream.H2StreamStateMachine.request_received` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_ريكويست_سينت` | `h2.stream.H2StreamStateMachine.request_sent` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_الت_سفك` | `h2.stream.H2StreamStateMachine.send_alt_svc` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_بوش_بروميس` | `h2.stream.H2StreamStateMachine.send_push_promise` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_بوش_عند_كلوسيد_تدفق` | `h2.stream.H2StreamStateMachine.send_push_on_closed_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_جديد_بوشيد_تدفق` | `h2.stream.H2StreamStateMachine.send_new_pushed_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_ريسيت_تدفق` | `h2.stream.H2StreamStateMachine.send_reset_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_عند_كلوسيد_تدفق` | `h2.stream.H2StreamStateMachine.send_on_closed_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_نهاية_تدفق` | `h2.stream.H2StreamStateMachine.send_end_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_سيند_ينفورماتيونال_ريسبونس` | `h2.stream.H2StreamStateMachine.send_informational_response` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_حالة_ماتشين_نافذة_وبداتيد` | `h2.stream.H2StreamStateMachine.window_updated` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريسيت_تدفق` | `h2.stream.H2Stream.reset_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريسيف_الت_سفك` | `h2.stream.H2Stream.receive_alt_svc` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريسيف_بوش_بروميس_ين_باند` | `h2.stream.H2Stream.receive_push_promise_in_band` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريسيف_بيانات` | `h2.stream.H2Stream.receive_data` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريسيف_كونتينواتيون` | `h2.stream.H2Stream.receive_continuation` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريسيف_نافذة_حدّث` | `h2.stream.H2Stream.receive_window_update` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريسيف_هيديرس` | `h2.stream.H2Stream.receive_headers` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ريموتيلي_بوشيد` | `h2.stream.H2Stream.remotely_pushed` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_سيند_بيانات` | `h2.stream.H2Stream.send_data` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_سيند_هيديرس` | `h2.stream.H2Stream.send_headers` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_لوكالي_بوشيد` | `h2.stream.H2Stream.locally_pushed` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_نهاية_تدفق` | `h2.stream.H2Stream.end_stream` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_وبجراد` | `h2.stream.H2Stream.upgrade` | دالة |
| `إتش_تو_تدفق_H_2_تدفق_ينكريس_فلو_كونترول_نافذة` | `h2.stream.H2Stream.increase_flow_control_window` | دالة |
| `إتش_تو_تدفق_تدفق_حالة` | `h2.stream.StreamState` | دالة |
| `إتش_تو_تدفق_تدفق_كلوسيد_حسب` | `h2.stream.StreamClosedBy` | دالة |
| `إتش_تو_تدفق_تدفق_ينبوتس` | `h2.stream.StreamInputs` | دالة |
| `إتش_تو_سيتينجس_تشانجيد_سيتينج` | `h2.settings.ChangedSetting` | دالة |
| `إتش_تو_سيتينجس_سيتينج_كوديس` | `h2.settings.SettingCodes` | دالة |
| `إتش_تو_سيتينجس_سيتينجس` | `h2.settings.Settings` | دالة |
| `إتش_تو_سيتينجس_سيتينجس_اكنوليدج` | `h2.settings.Settings.acknowledge` | دالة |
| `إتش_تو_سيتينجس_سيتينجس_فاليدات_ريسيفيد_سيتينج` | `h2.settings.Settings.validate_received_setting` | دالة |
| `إتش_تو_فرام_بوفير_فرام_بوفير` | `h2.frame_buffer.FrameBuffer` | دالة |
| `إتش_تو_فرام_بوفير_فرام_بوفير_أضف_بيانات` | `h2.frame_buffer.FrameBuffer.add_data` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون` | `h2.connection.H2Connection` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_أغلق_كونيكتيون` | `h2.connection.H2Connection.close_connection` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_ادفيرتيس_التيرناتيف_سيرفيك` | `h2.connection.H2Connection.advertise_alternative_service` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_اكنوليدج_ريسيفيد_بيانات` | `h2.connection.H2Connection.acknowledge_received_data` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_امسح_اوتباوند_بيانات_بوفير` | `h2.connection.H2Connection.clear_outbound_data_buffer` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_بريوريتيز` | `h2.connection.H2Connection.prioritize` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_بوش_تدفق` | `h2.connection.H2Connection.push_stream` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_بيانات_إلى_سيند` | `h2.connection.H2Connection.data_to_send` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_بينج` | `h2.connection.H2Connection.ping` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_جلب_التالي_افيلابل_تدفق_يد` | `h2.connection.H2Connection.get_next_available_stream_id` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_حالة_ماتشين` | `h2.connection.H2ConnectionStateMachine` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_حالة_ماتشين_بروسيس_ينبوت` | `h2.connection.H2ConnectionStateMachine.process_input` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_حدّث_سيتينجس` | `h2.connection.H2Connection.update_settings` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_ريسيت_تدفق` | `h2.connection.H2Connection.reset_stream` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_ريسيف_بيانات` | `h2.connection.H2Connection.receive_data` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_ريموت_فلو_كونترول_نافذة` | `h2.connection.H2Connection.remote_flow_control_window` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_سيند_بيانات` | `h2.connection.H2Connection.send_data` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_سيند_هيديرس` | `h2.connection.H2Connection.send_headers` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_لوكال_فلو_كونترول_نافذة` | `h2.connection.H2Connection.local_flow_control_window` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_نهاية_تدفق` | `h2.connection.H2Connection.end_stream` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_ينكريمينت_فلو_كونترول_نافذة` | `h2.connection.H2Connection.increment_flow_control_window` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_ينيتيات_كونيكتيون` | `h2.connection.H2Connection.initiate_connection` | دالة |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_ينيتيات_وبجراد_كونيكتيون` | `h2.connection.H2Connection.initiate_upgrade_connection` | دالة |
| `إتش_تو_كونيكتيون_الويد_تدفق_I_دس` | `h2.connection.AllowedStreamIDs` | دالة |
| `إتش_تو_كونيكتيون_كونيكتيون_حالة` | `h2.connection.ConnectionState` | دالة |
| `إتش_تو_كونيكتيون_كونيكتيون_ينبوتس` | `h2.connection.ConnectionInputs` | دالة |
| `إتش_تو_نوافذ_نافذة_ماناجير` | `h2.windows.WindowManager` | دالة |
| `إتش_تو_نوافذ_نافذة_ماناجير_بروسيس_بايتات` | `h2.windows.WindowManager.process_bytes` | دالة |
| `إتش_تو_نوافذ_نافذة_ماناجير_نافذة_كونسوميد` | `h2.windows.WindowManager.window_consumed` | دالة |
| `إتش_تو_نوافذ_نافذة_ماناجير_نافذة_وبينيد` | `h2.windows.WindowManager.window_opened` | دالة |
| `إتش_تو_وتيليتيس_اوثوريتي_فروم_هيديرس` | `h2.utilities.authority_from_headers` | دالة |
| `إتش_تو_وتيليتيس_جوارد_ينكريمينت_نافذة` | `h2.utilities.guard_increment_window` | دالة |
| `إتش_تو_وتيليتيس_حجم_حد_قاموس` | `h2.utilities.SizeLimitDict` | دالة |
| `إتش_تو_وتيليتيس_فاليدات_اوتباوند_هيديرس` | `h2.utilities.validate_outbound_headers` | دالة |
| `إتش_تو_وتيليتيس_فاليدات_هيديرس` | `h2.utilities.validate_headers` | دالة |
| `إتش_تو_وتيليتيس_نورماليز_اوتباوند_هيديرس` | `h2.utilities.normalize_outbound_headers` | دالة |
| `إتش_تو_وتيليتيس_نورماليز_ينباوند_هيديرس` | `h2.utilities.normalize_inbound_headers` | دالة |
| `إتش_تو_وتيليتيس_هل_ينفورماتيونال_ريسبونس` | `h2.utilities.is_informational_response` | دالة |
| `إتش_تو_وتيليتيس_هيدير_فاليداتيون_أعلام` | `h2.utilities.HeaderValidationFlags` | دالة |
| `إتش_تو_وتيليتيس_وتف_8_ينكود_هيديرس` | `h2.utilities.utf8_encode_headers` | دالة |
| `إتش_تو_وتيليتيس_يكستراكت_ميثود_هيدير` | `h2.utilities.extract_method_header` | دالة |
| `إتش_تو_يرورس_خطأ_كوديس` | `h2.errors.ErrorCodes` | دالة |
| `إتش_تو_يفينتس_التيرناتيف_سيرفيك_افيلابل` | `h2.events.AlternativeServiceAvailable` | دالة |
| `إتش_تو_يفينتس_بريوريتي_وبداتيد` | `h2.events.PriorityUpdated` | دالة |
| `إتش_تو_يفينتس_بوشيد_تدفق_ريسيفيد` | `h2.events.PushedStreamReceived` | دالة |
| `إتش_تو_يفينتس_بيانات_ريسيفيد` | `h2.events.DataReceived` | دالة |
| `إتش_تو_يفينتس_بينج_اك_ريسيفيد` | `h2.events.PingAckReceived` | دالة |
| `إتش_تو_يفينتس_بينج_ريسيفيد` | `h2.events.PingReceived` | دالة |
| `إتش_تو_يفينتس_تدفق_ريسيت` | `h2.events.StreamReset` | دالة |
| `إتش_تو_يفينتس_تدفق_ينديد` | `h2.events.StreamEnded` | دالة |
| `إتش_تو_يفينتس_تريليرس_ريسيفيد` | `h2.events.TrailersReceived` | دالة |
| `إتش_تو_يفينتس_ريسبونس_ريسيفيد` | `h2.events.ResponseReceived` | دالة |
| `إتش_تو_يفينتس_ريكويست_ريسيفيد` | `h2.events.RequestReceived` | دالة |
| `إتش_تو_يفينتس_ريموت_سيتينجس_تشانجيد` | `h2.events.RemoteSettingsChanged` | دالة |
| `إتش_تو_يفينتس_ريموت_سيتينجس_تشانجيد_فروم_سيتينجس` | `h2.events.RemoteSettingsChanged.from_settings` | دالة |
| `إتش_تو_يفينتس_سيتينجس_اكنوليدجيد` | `h2.events.SettingsAcknowledged` | دالة |
| `إتش_تو_يفينتس_كونيكتيون_تيرميناتيد` | `h2.events.ConnectionTerminated` | دالة |
| `إتش_تو_يفينتس_نافذة_وبداتيد` | `h2.events.WindowUpdated` | دالة |
| `إتش_تو_يفينتس_ونكنون_فرام_ريسيفيد` | `h2.events.UnknownFrameReceived` | دالة |
| `إتش_تو_يفينتس_يفينت` | `h2.events.Event` | دالة |
| `إتش_تو_يفينتس_ينفورماتيونال_ريسبونس_ريسيفيد` | `h2.events.InformationalResponseReceived` | دالة |
| `إتش_تو_يكسيبتيونس_H_2_خطأ` | `h2.exceptions.H2Error` | دالة |
| `إتش_تو_يكسيبتيونس_RFC_1122_خطأ` | `h2.exceptions.RFC1122Error` | دالة |
| `إتش_تو_يكسيبتيونس_بروتوكول_خطأ` | `h2.exceptions.ProtocolError` | دالة |
| `إتش_تو_يكسيبتيونس_تدفق_ID_تو_لو_خطأ` | `h2.exceptions.StreamIDTooLowError` | دالة |
| `إتش_تو_يكسيبتيونس_تدفق_كلوسيد_خطأ` | `h2.exceptions.StreamClosedError` | دالة |
| `إتش_تو_يكسيبتيونس_تو_كثير_ستريمس_خطأ` | `h2.exceptions.TooManyStreamsError` | دالة |
| `إتش_تو_يكسيبتيونس_دينيال_من_سيرفيك_خطأ` | `h2.exceptions.DenialOfServiceError` | دالة |
| `إتش_تو_يكسيبتيونس_فرام_بيانات_ميسينج_خطأ` | `h2.exceptions.FrameDataMissingError` | دالة |
| `إتش_تو_يكسيبتيونس_فرام_تو_لارج_خطأ` | `h2.exceptions.FrameTooLargeError` | دالة |
| `إتش_تو_يكسيبتيونس_فلو_كونترول_خطأ` | `h2.exceptions.FlowControlError` | دالة |
| `إتش_تو_يكسيبتيونس_نو_افيلابل_تدفق_ID_خطأ` | `h2.exceptions.NoAvailableStreamIDError` | دالة |
| `إتش_تو_يكسيبتيونس_نو_سوتش_تدفق_خطأ` | `h2.exceptions.NoSuchStreamError` | دالة |
| `إتش_تو_يكسيبتيونس_ونسوبورتيد_فرام_خطأ` | `h2.exceptions.UnsupportedFrameError` | دالة |
| `إتش_تو_يكسيبتيونس_ينفاليد_بودي_طول_خطأ` | `h2.exceptions.InvalidBodyLengthError` | دالة |
| `إتش_تو_يكسيبتيونس_ينفاليد_سيتينجس_قيمة_خطأ` | `h2.exceptions.InvalidSettingsValueError` | دالة |
| `إتش_تو_تدفق_TYPE_تشيكينج` | `h2.stream.TYPE_CHECKING` | ثابت |
| `إتش_تو_تدفق_تدفق_حالة_HALF_كلوسيد_LOCAL` | `h2.stream.StreamState.HALF_CLOSED_LOCAL` | ثابت |
| `إتش_تو_تدفق_تدفق_حالة_HALF_كلوسيد_ريموت` | `h2.stream.StreamState.HALF_CLOSED_REMOTE` | ثابت |
| `إتش_تو_تدفق_تدفق_حالة_IDLE` | `h2.stream.StreamState.IDLE` | ثابت |
| `إتش_تو_تدفق_تدفق_حالة_OPEN` | `h2.stream.StreamState.OPEN` | ثابت |
| `إتش_تو_تدفق_تدفق_حالة_ريسيرفيد_LOCAL` | `h2.stream.StreamState.RESERVED_LOCAL` | ثابت |
| `إتش_تو_تدفق_تدفق_حالة_ريسيرفيد_ريموت` | `h2.stream.StreamState.RESERVED_REMOTE` | ثابت |
| `إتش_تو_تدفق_تدفق_حالة_كلوسيد` | `h2.stream.StreamState.CLOSED` | ثابت |
| `إتش_تو_سيتينجس_سيتينج_كوديس_MAX_FRAME_SIZE` | `h2.settings.SettingCodes.MAX_FRAME_SIZE` | ثابت |
| `إتش_تو_سيتينجس_سيتينج_كوديس_MAX_كونكورينت_ستريمس` | `h2.settings.SettingCodes.MAX_CONCURRENT_STREAMS` | ثابت |
| `إتش_تو_سيتينجس_سيتينج_كوديس_MAX_هيدير_LIST_SIZE` | `h2.settings.SettingCodes.MAX_HEADER_LIST_SIZE` | ثابت |
| `إتش_تو_سيتينجس_سيتينج_كوديس_هيدير_TABLE_SIZE` | `h2.settings.SettingCodes.HEADER_TABLE_SIZE` | ثابت |
| `إتش_تو_سيتينجس_سيتينج_كوديس_ينابل_PUSH` | `h2.settings.SettingCodes.ENABLE_PUSH` | ثابت |
| `إتش_تو_سيتينجس_سيتينج_كوديس_ينابل_كونيكت_بروتوكول` | `h2.settings.SettingCodes.ENABLE_CONNECT_PROTOCOL` | ثابت |
| `إتش_تو_سيتينجس_سيتينج_كوديس_ينيتيال_نافذة_SIZE` | `h2.settings.SettingCodes.INITIAL_WINDOW_SIZE` | ثابت |
| `إتش_تو_فرام_بوفير_TYPE_تشيكينج` | `h2.frame_buffer.TYPE_CHECKING` | ثابت |
| `إتش_تو_فرام_بوفير_كونتينواتيون_باكلوج` | `h2.frame_buffer.CONTINUATION_BACKLOG` | ثابت |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_MAX_كلوسيد_ستريمس` | `h2.connection.H2Connection.MAX_CLOSED_STREAMS` | ثابت |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_MAX_نافذة_ينكريمينت` | `h2.connection.H2Connection.MAX_WINDOW_INCREMENT` | ثابت |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_افتراضي_MAX_اوتباوند_FRAME_SIZE` | `h2.connection.H2Connection.DEFAULT_MAX_OUTBOUND_FRAME_SIZE` | ثابت |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_افتراضي_MAX_هيدير_LIST_SIZE` | `h2.connection.H2Connection.DEFAULT_MAX_HEADER_LIST_SIZE` | ثابت |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_افتراضي_MAX_ينباوند_FRAME_SIZE` | `h2.connection.H2Connection.DEFAULT_MAX_INBOUND_FRAME_SIZE` | ثابت |
| `إتش_تو_كونيكتيون_H_2_كونيكتيون_هيغيست_الويد_تدفق_ID` | `h2.connection.H2Connection.HIGHEST_ALLOWED_STREAM_ID` | ثابت |
| `إتش_تو_كونيكتيون_TYPE_تشيكينج` | `h2.connection.TYPE_CHECKING` | ثابت |
| `إتش_تو_كونيكتيون_الويد_تدفق_I_دس_EVEN` | `h2.connection.AllowedStreamIDs.EVEN` | ثابت |
| `إتش_تو_كونيكتيون_الويد_تدفق_I_دس_ODD` | `h2.connection.AllowedStreamIDs.ODD` | ثابت |
| `إتش_تو_نوافذ_لارجيست_FLOW_كونترول_نافذة` | `h2.windows.LARGEST_FLOW_CONTROL_WINDOW` | ثابت |
| `إتش_تو_وتيليتيس_SIGIL` | `h2.utilities.SIGIL` | ثابت |
| `إتش_تو_وتيليتيس_TYPE_تشيكينج` | `h2.utilities.TYPE_CHECKING` | ثابت |
| `إتش_تو_وتيليتيس_ينفورماتيونال_START` | `h2.utilities.INFORMATIONAL_START` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_FLOW_كونترول_ERROR` | `h2.errors.ErrorCodes.FLOW_CONTROL_ERROR` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_FRAME_SIZE_ERROR` | `h2.errors.ErrorCodes.FRAME_SIZE_ERROR` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_HTTP_1_1_ريكويريد` | `h2.errors.ErrorCodes.HTTP_1_1_REQUIRED` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_NO_ERROR` | `h2.errors.ErrorCodes.NO_ERROR` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_بروتوكول_ERROR` | `h2.errors.ErrorCodes.PROTOCOL_ERROR` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_تدفق_كلوسيد` | `h2.errors.ErrorCodes.STREAM_CLOSED` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_ريفوسيد_تدفق` | `h2.errors.ErrorCodes.REFUSED_STREAM` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_سيتينجس_مهلة` | `h2.errors.ErrorCodes.SETTINGS_TIMEOUT` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_كانسيل` | `h2.errors.ErrorCodes.CANCEL` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_كومبريسيون_ERROR` | `h2.errors.ErrorCodes.COMPRESSION_ERROR` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_كونيكت_ERROR` | `h2.errors.ErrorCodes.CONNECT_ERROR` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_يناديكوات_سيكوريتي` | `h2.errors.ErrorCodes.INADEQUATE_SECURITY` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_ينتيرنال_ERROR` | `h2.errors.ErrorCodes.INTERNAL_ERROR` | ثابت |
| `إتش_تو_يرورس_خطأ_كوديس_ينهانك_YOUR_CALM` | `h2.errors.ErrorCodes.ENHANCE_YOUR_CALM` | ثابت |
| `إتش_تو_يفينتس_TYPE_تشيكينج` | `h2.events.TYPE_CHECKING` | ثابت |
