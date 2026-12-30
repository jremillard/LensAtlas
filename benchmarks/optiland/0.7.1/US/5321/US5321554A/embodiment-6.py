"""Wide-angle lens, 9 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (979.796, 5.413, 1.77279),  # 1
    (94.079, 99.066, None),
    (276.586, 29.774, 1.77279),
    (126.733, 104.566, 1.62004),
    (-525.89, 18.135, None),  # 5
    (169.788, 43.307, 1.57501),
    (-71.525, 10.826, 1.7481),
    (-3830.195, 16.24, None),
    (-16113.44, 37.352, 1.77279),
    (-104.122, 10.826, 1.80518),  # 10
    (234.356, 7.037, None),
    (-303.505, 14.616, 1.62041),
    (-98.727, 1.082, None),
    (751.268, 18.947, 1.62041),
    (-212.51, 206.762, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5321554A/embodiment-6")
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
