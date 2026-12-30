"""Camera lens for an endoscope with a color-separating prism, 6 elements, 16.6 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.82  # no value depends on it

POSITIONS = {  # d12, d14
    1: (2.923, 3.18),
    2: (2.353, 3.75),
    3: (1.503, 4.6),
}


def rows(d12, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.7, 1.7682),  # 1
        (INF, 0.0, None),
        (INF, 0.0, None),
        (11.73, 1.535, 1.91048),
        (-68.406, 2.109, None),  # 5
        (-17.344, 0.7, 1.73432),
        (8.46, 2.132, None),
        (-7.258, 2.261, 1.70444),
        (20.948, 2.8, 1.73234),
        (-11.199, 0.0, None),  # 10
        (-55.764, 1.672, 1.73234),
        (-17.236, d12, None),
        (21.247, 2.113, 1.6998),
        (-47.976, d14, None),
        (INF, 1.09, 1.515),  # 15
        (INF, 0.7, None),
        (INF, 12.0, 1.60718),
        (INF, 0.93, None),
        (INF, 0.7, 1.51872),
        (INF, 0.5, 1.51872),  # 20
        (INF, 0.4, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11675204B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
