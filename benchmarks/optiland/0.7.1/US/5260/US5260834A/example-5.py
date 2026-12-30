"""Zoom lens, 7 elements, 7.5 to 24 mm, f/2.62 to 4.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d20
    1: (0.763, 8.905, 5.364, 3.78, 0.999874),
    2: (5.939, 3.728, 3.668, 5.476, 0.999916),
    3: (8.968, 0.7, 0.721, 8.422, 1.000345),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0003235, -2.3201e-05, -5.4541e-08),
    14: (0.0, -0.0015595, -2.355e-06, -4.028e-06),
}  # fmt: skip


def rows(d4, d8, d9, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (21.9353, 0.8118, 1.84666),  # 1
        (12.7786, 0.6952, None),
        (19.3013, 2.4356, 1.6968),
        (-35.406, d4, None),
        (-24.6054, 0.7986, 1.6968),  # 5
        (5.4442, 0.6944, None),
        (5.8118, 1.1753, 1.84666),
        (9.2278, d8, None),
        (INF, d9, None),
        (5.5808, 2.7787, 1.6935),  # 10
        (-24.4747, 0.8598, None),
        (46.954, 0.7006, 1.84666),
        (5.5217, 1.1696, None),
        (5.864, 1.6469, 1.6935),
        (12.2989, d15, None),  # 15
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),
        (INF, 0.45, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260834A/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
