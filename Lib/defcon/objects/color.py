
class Color(str):

    """
    This object represents a color. This object is immutable.

    The initial argument can be either a color string as defined in the UFO
    specification or a sequence of (red, green, blue, alpha) components.

    By calling str(colorObject) you will get a UFO compatible color string.
    You can also iterate over the object to create a sequence::

        colorTuple = tuple(colorObject)
    """

    def __new__(self, value):
        # keep the exact components of another Color (#236)
        components = getattr(value, "_components", None)
        # convert from string
        if isinstance(value, str):
            value = _stringToSequence(value)
        r, g, b, a = value
        if components is not None:
            r, g, b, a = components
        # validate the values
        color = (("r", r), ("g", g), ("b", b), ("a", a))
        for component, v in color:
            if v < 0 or v > 1:
                raise ValueError("The color for %s (%s) is not between 0 and 1." % (component, str(v)))
        # convert back to a normalized string
        s = ",".join((_stringify(r), _stringify(g), _stringify(b), _stringify(a)))
        # call the super
        obj = super(Color, self).__new__(Color, s)
        # the string above is rounded, so remember the exact
        # components for iteration and the component attributes
        obj._components = (r, g, b, a)
        return obj

    def _get_components(self):
        components = getattr(self, "_components", None)
        if components is None:
            components = _stringToSequence(self)
        return components

    def __iter__(self):
        return iter(self._get_components())

    def _get_r(self):
        return self._get_components()[0]

    r = property(_get_r, "The red component.")

    def _get_g(self):
        return self._get_components()[1]

    g = property(_get_g, "The green component.")

    def _get_b(self):
        return self._get_components()[2]

    b = property(_get_b, "The blue component.")

    def _get_a(self):
        return self._get_components()[3]

    a = property(_get_a, "The alpha component.")


def _stringToSequence(value):
    r, g, b, a = [i.strip() for i in value.split(",")]
    value = []
    for component in (r, g, b, a):
        try:
            v = int(component)
            value.append(v)
            continue
        except ValueError:
            pass
        v = float(component)
        value.append(v)
    return value


def _stringify(v):
    """
    >>> _stringify(1)
    '1'
    >>> _stringify(.1)
    '0.1'
    >>> _stringify(.01)
    '0.01'
    >>> _stringify(.001)
    '0.001'
    >>> _stringify(.0001)
    '0.0001'
    >>> _stringify(.00001)
    '0.00001'
    >>> _stringify(.000001)
    '0'
    >>> _stringify(.000005)
    '0.00001'
    """
    # it's an int
    i = int(v)
    if v == i:
        return str(i)
    # it's a float
    else:
        # find the shortest possible float
        for i in range(1, 6):
            s = "%%.%df" % i
            s = s % v
            if float(s) == v:
                break
        # see if the result can be converted to an int
        f = float(s)
        i = int(f)
        if f == i:
            return str(i)
        # otherwise return the float
        return s


if __name__ == "__main__":
    import doctest
    doctest.testmod()
