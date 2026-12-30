"""Tele zoom with fixed rear part, 103.8 to 194.9 mm, F/4.5, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d21
    1: (1.11, 11.5, 61.185129),
    2: (37.42, 7.19, 61.156654),
    3: (55.16, 3.23, 61.15397),
}


def rows(d4, d9, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (95.99, 2.2, 1.80518),  # 1
        (60.61, 1.3, None),
        (63.52, 6.5, 1.61375),
        (-397.46, d4, None),
        (197.04, 1.8, 1.6968),  # 5
        (42.49, 4.24, None),
        (-39.35, 1.8, 1.713),
        (43.5, 4.0, 1.84666),
        (538.7, d9, None),
        (93.78, 6.5, 1.735),  # 10
        (-32.38, 1.9, 1.80518),
        (-53.89, 1.5, None),
        (INF, 1.5, None),
        (77.08, 4.0, 1.713),
        (-449.05, 1.5, None),  # 15
        (-61.55, 1.8, 1.84666),
        (-180.62, 80.49, None),
        (-29.21, 2.0, 1.56732),
        (-37.91, 0.15, None),
        (-821.63, 3.5, 1.713),  # 20
        (-98.29, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4478496A/example-3")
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
