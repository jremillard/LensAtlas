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
    1: (INF, 1.21),
    2: (4779.17, 3.2),
    3: (566.607, 20.47),
}


def rows(d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (70.363, 9.63, 1.804),  # 1
        (519.203, 0.2, None),
        (38.341, 10.15, 1.56907),
        (114.782, 3.46, None),
        (255.536, 10.45, 1.74077),  # 5
        (24.117, 6.94, None),
        (INF, 6.46, None),
        (-39.95, 2.2, 1.62588),
        (40.808, 7.05, 1.8044),
        (-63.414, 0.2, None),  # 10
        (199.812, 3.93, 1.7495),
        (-121.757, d12, None),
        (163.412, 2.4, 1.71736),
        (50.058, 4.05, None),
        (58.774, 7.14, 1.62004),  # 15
        (-1556.108, 39.55, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549343B2/embodiment-3")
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
