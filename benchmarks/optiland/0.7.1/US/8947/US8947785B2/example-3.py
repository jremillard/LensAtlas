"""Magnifying endoscope objective, 9 elements, 1 to 1.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d12
    1: (0.163, 1.274),
    2: (1.299, 0.139),
}


def rows(d9, d12):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (6.88, 0.341, 1.883),  # 1
        (1.121, 0.431, None),
        (INF, 0.227, 1.699),
        (INF, 0.158, None),
        (-3.914, 0.265, 1.883),  # 5
        (1.189, 0.732, 1.5174),
        (-2.517, 1.228, None),
        (2.972, 0.46, 1.497),
        (-1.658, d9, None),
        (7.114, 0.598, 1.6727),  # 10
        (-0.841, 0.227, 1.883),
        (5.944, d12, None),
        (2.381, 0.782, 1.5174),
        (-2.607, 0.076, None),
        (12.178, 0.853, 1.4388),  # 15
        (-1.303, 0.303, 1.9229),
        (-3.35, 0.648, None),
        (INF, 2.422, 1.5592),
        (INF, 0.227, 1.5163),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8947785B2/example-3")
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
print(json.dumps(out))
