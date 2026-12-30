"""Camera lens, 16 elements, 13.3 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 16
EPD = 0.66  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d32
    1: (INF, 4.0, 47.98, 16.1),
    2: (450.0, 5.25, 46.21, 16.63),
}


def rows(d6, d13, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (121.106, 3.5, 1.7762),  # 1
        (51.885, 14.5, None),
        (314.112, 10.5, 1.48915),
        (-123.225, 0.2, None),
        (119.817, 2.4, 1.82548),  # 5
        (37.299, d6, None),
        (37.044, 16.5, 1.59667),
        (-198.975, 0.3, None),
        (66.664, 2.1, 1.88814),
        (25.949, 6.5, None),  # 10
        (65.131, 10.5, 1.81264),
        (-41.5, 2.1, 1.88814),
        (56.384, d13, None),
        (-174.913, 2.0, 1.72309),
        (37.755, 11.0, 1.7231),  # 15
        (271.341, 12.2, None),
        (-133.844, 3.1, 1.81264),
        (103.876, 25.0, 1.5343),
        (-66.92, 3.5, None),
        (-583.432, 6.7, 1.48915),  # 20
        (-175.412, 0.3, None),
        (89.254, 12.2, 1.49845),
        (-129.836, 0.3, None),
        (82.896, 2.9, 1.83931),
        (45.162, 2.4, None),  # 25
        (48.245, 13.5, 1.49845),
        (-317.163, 0.2, None),
        (73.299, 9.0, 1.49845),
        (-4153.7, 2.0, None),
        (INF, 50.5, 1.69979),  # 30
        (INF, 18.5, 1.51872),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159493A/embodiment-4")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
