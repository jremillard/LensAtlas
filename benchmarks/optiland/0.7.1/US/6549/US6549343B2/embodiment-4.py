"""Camera lens, 8 elements, 94 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (INF, 1.2),
    2: (4772.8, 3.2),
    3: (565.318, 20.29),
}


def rows(d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (70.709, 7.09, 1.6968),  # 1
        (1072.545, 0.2, None),
        (41.111, 11.93, 1.5924),
        (130.062, 4.29, None),
        (407.601, 10.37, 1.71736),  # 5
        (24.287, 6.64, None),
        (INF, 6.31, None),
        (-35.407, 2.32, 1.58144),
        (38.907, 7.59, 1.72916),
        (-57.457, 0.2, None),  # 10
        (172.273, 4.28, 1.7847),
        (-109.229, d12, None),
        (99.307, 2.4, 1.61293),
        (45.275, 4.07, None),
        (59.745, 4.99, 1.48749),  # 15
        (-7020.083, 41.13, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549343B2/embodiment-4")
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
out["bf_1"] = focus(lens)
print(json.dumps(out))
