"""US9939609B2/table-1: zoom lens, 16 elements, 8.901 to 8.687 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 21.0
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d26; the patent prints NA 0.42 at the object. F/4 is used here, no result depends on it
    1: (8.9012, 4.0, 25.0, 72.766672),
    2: (8.7928, 4.0, 15.0, 72.774308),
    3: (8.687, 4.0, 5.0, 72.78196),
}


def rows(d9, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (-29.897, 3.05, (2.00272, 19.3)),  # 1
        (-20.47, 0.7, None),
        (197.928, 2.59, (1.78472, 25.7)),
        (61.303, 5.7, (1.497, 81.6)),
        (-28.017, 0.7, None),  # 5
        (86.348, 3.61, (1.437, 95.1)),
        (-79.022, 0.9, (1.7552, 27.5)),
        (38.024, 5.57, (1.437, 95.1)),
        (-42.534, d9, None),
        (55.313, 0.9, (1.6968, 55.5)),  # 10: stop
        (26.336, 6.73, (1.437, 95.1)),
        (-36.939, 5.363, None),
        (-35.216, 0.9, (1.8061, 33.3)),
        (-67.691, 2.847, None),
        (-130.282, 0.9, (1.5927, 35.4)),  # 15
        (22.294, 4.15, (2.00069, 25.5)),
        (84.223, 3.74, None),
        (-32.682, 0.9, (1.6727, 32.2)),
        (501.532, 1.51, None),
        (46.793, 5.78, (1.497, 81.6)),  # 20
        (-25.632, 0.9, (2.00069, 25.5)),
        (-37.853, 26.709, None),
        (31.817, 3.38, (1.7552, 27.5)),
        (INF, 21.832, None),
        (-12.065, 0.9, (1.8042, 46.5)),  # 25
        (188.983, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US9939609B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number))
print(json.dumps(out))
