"""Wide-angle lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K
    3: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (765.025, 21.857, 1.7847),  # 1
    (INF, 5.464, 1.77279),
    (97.48, 105.464, None),
    (191.485, 24.59, 1.77279),
    (81.967, 107.65, 1.60342),  # 5
    (497.718, 1.639, None),
    (157.923, 43.715, 1.62374),
    (-8253.032, 16.393, None),
    (-790.556, 19.672, 1.58913),
    (-55.464, 10.928, 1.74443),  # 10
    (-183.059, 11.475, None),
    (-250.013, 29.508, 1.80518),
    (353.551, 10.928, None),
    (-245.901, 14.754, 1.62041),
    (-98.36, 1.092, None),  # 15
    (398.906, 20.764, 1.62041),
    (-216.742, 201.662, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477388A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
