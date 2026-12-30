"""Zoom lens, 12 elements, 36.299 to 77.89 mm, f/3.69 to 6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d23
    1: (3.3902, 1.6192, 14.6856, 6.198847),
    2: (7.6939, 3.0534, 9.1012, 18.074943),
    3: (13.7691, 5.0785, 4.4111, 30.292256),
}


def rows(d6, d11, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-140.041, 1.5, 1.80384),  # 1
        (28.595, 1.0, None),
        (29.422, 5.3, 1.62041),
        (-43.637, 0.1, None),
        (23.362, 2.6, 1.62041),  # 5
        (43.413, d6, None),
        (-22.611, 1.1, 1.80411),
        (14.355, 3.1, 1.74077),
        (-57.808, 0.8, None),
        (-160.21, 2.0, 1.5186),  # 10
        (-19.004, d11, None),
        (INF, 2.0, None),
        (-14.37, 5.7, 1.5186),
        (-9.069, 1.4, 1.86074),
        (-13.774, 0.1, None),  # 15
        (70.726, 2.7, 1.5186),
        (-26.349, d17, None),
        (-31.599, 3.4, 1.79504),
        (-18.398, 2.2, None),
        (-17.49, 1.3, 1.84042),  # 20
        (-90.003, 4.0, None),
        (-19.905, 1.4, 1.713),
        (-54.4, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530593A/embodiment-5")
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
