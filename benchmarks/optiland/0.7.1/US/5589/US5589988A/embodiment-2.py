"""Camera lens, 8 elements, 35.7 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d15
    1: (7.2, 4.95, 38.0),
    2: (1.12, 3.61, 44.496346),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.40565, -1.088217e-05, 1.722685e-08, -6.285167e-11, 1.329922e-13),
}  # fmt: skip


def rows(d5, d8, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (121.55, 2.0, 1.7481),  # 1
        (32.394, 10.3, None),
        (-112.132, 16.0, 1.51454),
        (40.278, 8.0, 1.84042),
        (-111.346, d5, None),  # 5
        (39.83, 9.0, 1.84042),
        (-100.255, 3.29, 1.7552),
        (72.445, d8, None),
        (INF, 8.3, None),
        (-30.564, 1.4, 1.86074),  # 10
        (138.064, 1.3, None),
        (330.741, 10.6, 1.80411),
        (-39.363, 0.35, None),
        (-454.597, 4.8, 1.80411),
        (-41.961, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5589988A/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
