"""Zoom lens, 5 elements, 23.18 to 65.14 mm, f/5.9 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (3.011, 6.827, 7.781975),
    2: (7.52, 2.318, 24.230214),
    3: (9.496, 0.342, 41.525853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.00014986624, -1.6415063e-06, 1.2863429e-08, 1.4141156e-10, -9.5284569e-12, 0.0, 0.0),
    2: (0.0, 0.00016540843, -1.2668395e-06, 1.0712934e-08, 3.1438596e-10, -1.9454469e-11, 0.0, 0.0),
    6: (0.0, 7.4172425e-06, -0.00039519216, 6.127924e-05, -9.0611192e-06, 5.9325118e-07, 0.0, 0.0),
    7: (0.0, 0.0017627198, -0.0004741168, 8.6815508e-05, -1.1539539e-05, 6.4087769e-07, 0.0, 0.0),
    10: (-0.0174, -0.0004447529, 1.1112061e-05, -1.2334648e-06, 7.6215998e-08, -2.0244028e-09, 2.4479064e-11, -1.0954239e-13),
    11: (0.0, -0.00055031109, 3.0921325e-06, 1.238599e-07, -3.2350962e-09, 3.6112675e-11, -2.1846265e-13, 6.0374073e-16),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-100.0, 1.0, 1.84506),  # 1
        (112.224, 0.1, None),
        (8.911, 2.199, 1.522),
        (23.5, d4, None),
        (INF, 1.3, None),  # 5
        (46.512, 1.05, 1.522),
        (36.208, 1.479, None),
        (-10.0, 2.3, 1.6779),
        (-5.637, d9, None),
        (-13.931, 1.5, 1.522),  # 10
        (18.468, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-11")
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
