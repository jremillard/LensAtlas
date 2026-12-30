"""Camera lens, 11 elements, 28.25 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d21
    1: (2.287, 1.78, 37.025569),
    2: (0.5, 0.535, 42.187369),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 2.2416e-05, 2.5421e-08, -5.2061e-11, -6.6652e-14),
}  # fmt: skip


def rows(d4, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (63.1556, 2.2309, 1.83481),  # 1
        (23.4988, 7.4707, None),
        (73.9423, 4.1424, 1.80518),
        (-282.7096, d4, None),
        (80.3451, 1.7526, 1.51633),  # 5
        (22.0225, 7.4954, None),
        (-56.6543, 1.7515, 1.58144),
        (63.1483, 0.15, None),
        (31.8467, 7.2789, 1.816),
        (-29.3807, 1.7445, 1.7552),  # 10
        (-55.6671, d11, None),
        (25.0105, 2.7481, 1.7725),
        (32.1678, 6.2729, None),
        (INF, 5.6354, None),
        (-16.2897, 1.7981, 1.80518),  # 15
        (-21.9192, 0.8484, None),
        (-33.1947, 1.7817, 1.80518),
        (327.1839, 2.9319, 1.6779),
        (-48.0718, 0.15, None),
        (-693.9452, 5.7211, 1.741),  # 20
        (-22.5323, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559638A/embodiment-2")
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
