import six


class LogConfigTypesEnum(object):
    _values = (
        'json-file',
        'syslog',
        'journald',
        'gelf',
        'fluentd',
        'none'
    )
    JSON, SYSLOG, JOURNALD, GELF, FLUENTD, NONE = _values


class DictType(dict):
    def __init__(self, init):
        for k, v in six.iteritems(init):
            self[k] = v


class LogConfig(DictType):
    types = LogConfigTypesEnum

    def __init__(self, **kwargs):
        log_driver_type = kwargs.get('type', kwargs.get('Type'))
        config = kwargs.get('config', kwargs.get('Config')) or {}

        if config and not isinstance(config, dict):
            raise ValueError("LogConfig.config must be a dictionary")

        super(LogConfig, self).__init__({
            'Type': log_driver_type,
            'Config': config
        })

    @property
    def type(self):
        return self['Type']

    @type.setter
    def type(self, value):
        self['Type'] = value

    @property
    def config(self):
        return self['Config']

    def set_config_value(self, key, value):
        self.config[key] = value

    def unset_config(self, key):
        if key in self.config:
            del self.config[key]


class Ulimit(DictType):

    def __init__(self, **kwargs):
        """TODO: Implement this function"""
        pass

    @property
    def name(self):
        """TODO: Implement this function"""
        pass

    @name.setter
    def name(self, value):
        """TODO: Implement this function"""
        pass

    @property
    def soft(self):
        """TODO: Implement this function"""
        pass

    @soft.setter
    def soft(self, value):
        """TODO: Implement this function"""
        pass

    @property
    def hard(self):
        """TODO: Implement this function"""
        pass

    @hard.setter
    def hard(self, value):
        """TODO: Implement this function"""
        pass
