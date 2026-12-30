"""Camera lens, 8 elements, 100 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (28.799, 0.855, 1.5168),  # 1
    (25.206, 0.427, None),
    (22.613, 2.632, 1.4339),
    (-36.991, 1.381, None),
    (-34.414, 0.684, 1.757),  # 5
    (125.078, 1.776, None),
    (26.177, 1.538, 1.4875),
    (-407.01, 28.886, None),
    (-9.205, 0.256, 1.6779),
    (9.134, 0.684, 1.5827),  # 10
    (-20.903, 1.197, None),
    (55.207, 0.564, 1.5258),
    (-10.041, 1.709, None),
    (-16.682, 0.256, 1.67),
    (179.046, 27.005, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4126378A/embodiment-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
