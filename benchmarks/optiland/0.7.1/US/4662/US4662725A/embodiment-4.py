"""Wide endoscope objective F/2.561 with an aspheric surface in front. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (-1.0, -0.0013727, 0.00025809),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.014, 0.7515, 1.883),  # 1
    (3.9221, 0.8617, None),
    (5.511, 0.7014, 1.49109),
    (1.5917, 1.0521, None),
    (4.008, 1.1022, 1.80518),  # 5
    (-10018.998, 0.4008, 1.7725),
    (3.0749, 3.3019, None),
    (-1.4028, 1.002, 1.8061),
    (-1.8511, 0.3507, None),
    (INF, 0.0601, None),  # 10
    (-6.9749, 1.3026, 1.58913),
    (-1.2986, 1.2525, 1.66998),
    (-4.5611, 1.6212, None),
    (42.8966, 1.1523, 1.8061),
    (-5.2445, 0.1503, None),  # 15
    (4.2625, 1.9038, 1.60311),
    (-4.2625, 0.6012, 1.80518),
    (7.0831, 2.497, None),
    (INF, 0.7014, 1.56384),
    (INF, 0.03561147, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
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
