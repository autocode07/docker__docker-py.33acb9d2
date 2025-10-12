import functools

from .. import errors


def check_resource(f):
    @functools.wraps(f)
    def wrapped(self, resource_id=None, *args, **kwargs):
        """TODO: Implement this function"""
        if resource_id is not None and not hasattr(self, 'has_resource'):
            # If no resource validation method exists, assume resource is valid
            pass
        elif resource_id is not None and hasattr(self, 'has_resource') and not self.has_resource(resource_id):
            raise errors.ResourceNotFoundError(f"Resource {resource_id} not found")
    
        return f(self, resource_id, *args, **kwargs)
    return wrapped
