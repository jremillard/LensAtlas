"""Camera lens, 9 elements, 32 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14, d17
    1: (INF, 1.2, 5.2048),
    2: (440.23, 3.2351, 6.8141),
}


def rows(d14, d17):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (35.1646, 5.5, 1.59319),  # 1
        (329.7297, 0.3, None),
        (22.4968, 4.3, 1.59319),
        (61.9156, 0.2, None),
        (21.5844, 5.1, 1.816),  # 5
        (21.89, 1.3, None),
        (57.603, 1.3, 1.6727),
        (10.5222, 4.9, None),
        (INF, 4.0, None),
        (-11.2286, 1.3, 1.69895),  # 10
        (56.3405, 4.35, 1.883),
        (-19.0163, 0.15, None),
        (583.7537, 2.85, 1.755),
        (-32.8762, d14, None),
        (40.5457, 4.3, 1.883),  # 15
        (-30.1051, 1.4, 1.76182),
        (881.0656, d17, None),
        (INF, 0.5, 1.5168),
        (INF, 4.6, None),
        (INF, 1.87, 1.5168),  # 20
        (INF, 0.3, None),
        (INF, 0.7, 1.5168),
        (INF, 0.5, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8807854B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
