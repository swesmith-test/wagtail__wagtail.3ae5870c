import math


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __iter__(self):
        return iter((self.x, self.y))

    def __getitem__(self, key):
        return (self.x, self.y)[key]

    def __eq__(self, other):
        return tuple(self) == tuple(other)

    def __repr__(self):
        return "Vector(x: %d, y: %d)" % (self.x, self.y)


class Rect:

    def __init__(self, left, top, right, bottom):
        """TODO: Implement this function"""
        pass

    def _get_size(self):
        """TODO: Implement this function"""
        pass

    def _set_size(self, new_size):
        """TODO: Implement this function"""
        pass
    size = property(_get_size, _set_size)

    @property
    def width(self):
        """TODO: Implement this function"""
        pass

    @property
    def height(self):
        """TODO: Implement this function"""
        pass

    def _get_centroid(self):
        """TODO: Implement this function"""
        pass

    def _set_centroid(self, new_centroid):
        """TODO: Implement this function"""
        pass
    centroid = property(_get_centroid, _set_centroid)

    @property
    def x(self):
        """TODO: Implement this function"""
        pass

    @property
    def y(self):
        """TODO: Implement this function"""
        pass

    @property
    def centroid_x(self):
        """TODO: Implement this function"""
        pass

    @property
    def centroid_y(self):
        """TODO: Implement this function"""
        pass

    def as_tuple(self):
        """TODO: Implement this function"""
        pass

    def clone(self):
        """TODO: Implement this function"""
        pass

    def round(self):
        """
        Returns a new rect with all attributes rounded to integers
        """
        """TODO: Implement this function"""
        pass

    def move_to_clamp(self, other):
        """
        Moves this rect so it is completely covered by the rect in "other" and
        returns a new Rect instance.
        """
        """TODO: Implement this function"""
        pass

    def move_to_cover(self, other):
        """
        Moves this rect so it completely covers the rect specified in the
        "other" parameter and returns a new Rect instance.
        """
        """TODO: Implement this function"""
        pass

    def transform(self, transform):
        """TODO: Implement this function"""
        pass

    def __iter__(self):
        """TODO: Implement this function"""
        pass

    def __getitem__(self, key):
        """TODO: Implement this function"""
        pass

    def __eq__(self, other):
        """TODO: Implement this function"""
        pass

    def __repr__(self):
        """TODO: Implement this function"""
        pass

    @classmethod
    def from_point(cls, x, y, width, height):
        """TODO: Implement this function"""
        pass
