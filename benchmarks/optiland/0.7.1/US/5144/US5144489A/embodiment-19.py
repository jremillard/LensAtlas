"""Zoom lens, 10 elements, 32.959 to 82.461 mm, f/4.5 to 11.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.1361, 5.895044),
    2: (5.6081, 22.040469),
    3: (1.4001, 52.789724),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.96, 2.5, 1.5186),  # 1
        (56.121, 1.8, None),
        (-19.191, 1.6, 1.78797),
        (212.707, 2.0, None),
        (-47.795, 1.1, 1.77279),  # 5
        (12.353, 3.2, 1.717),
        (-23.658, 0.2, None),
        (24.957, 3.6, 1.53996),
        (-9.916, 1.1, 1.80384),
        (-16.667, 1.98, None),  # 10
        (-79.944, 1.1, 1.53172),
        (-38.463, d12, None),
        (-54.569, 3.3, 1.7495),
        (-16.852, 1.2, None),
        (-17.724, 1.0, 1.86994),  # 15
        (-279.144, 5.7, None),
        (-11.679, 1.2, 1.62041),
        (-26.8, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-19")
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
