"""Camera lens, 8 elements, 50 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d6, d12
    1: (INF, 0.4, 3.0372, 0.5),
    2: (81.041, 1.5, 3.5, 52.2678),
}


def rows(d2, d6, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (68.7064, 3.196, 1.803),  # 1
        (-199.4073, d2, None),
        (21.1341, 2.369, 1.7725),
        (32.8751, 1.001, None),
        (164.0109, 1.603, 1.59551),  # 5
        (18.9217, d6, None),
        (INF, 6.602, None),
        (-13.7437, 1.209, 1.69895),
        (-130.9168, 3.869, 1.7725),
        (-18.401, 0.14, None),  # 10
        (-196.6009, 3.915, 1.81554),
        (-36.0406, d12, None),
        (-126.389, 5.131, 1.717),
        (-26.9157, 1.083, None),
        (-25.7261, 1.8, 1.83481),  # 15
        (-72.1424, 38.507708, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5623371A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
