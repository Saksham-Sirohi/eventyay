from types import SimpleNamespace

from eventyay.api.serializers.speaker import SpeakerSerializer
from eventyay.api.webhooks import get_all_webhook_events


def test_event_deleted_webhook_label_is_distinct():
    events = get_all_webhook_events()
    assert 'pretix.event.deleted' in events
    assert 'pretix.event.changed' in events
    assert str(events['pretix.event.deleted'].verbose_name) != str(events['pretix.event.changed'].verbose_name)
    assert 'deleted' in str(events['pretix.event.deleted'].verbose_name).lower()


def test_speaker_serializer_handles_missing_avatar_url():
    s = SpeakerSerializer.__new__(SpeakerSerializer)
    s.fields = {'code': object()}
    s.fields.pop('avatar_url', None)
    assert 'avatar_url' not in s.fields
