"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -3.0345e-06, -6.5228e-11, 2.2421e-12, -2.5095e-15, -6.7241e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.38, 11.58, 1.713),  # 1
    (78.722, 7.38, None),
    (-110.97, 4.49, 1.84666),
    (221.875, 8.06, None),
    (58.648, 11.03, 1.6968),  # 5
    (-100.196, 0.5, None),
    (-880.033, 5.03, 1.4914),
    (392.977, 25.55, None),
    (-27.741, 3.83, 1.53241),
    (-125.821, 0.5, None),  # 10
    (-315.433, 7.05, 1.7725),
    (-109.32, 26.852468, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-37")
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
