"""Zoom lens, 6 elements, 30.8 to 117 mm, f/3.6 to 10.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d12
    1: (2.087, 15.03, 5.603346),
    2: (24.133, 5.69, 35.501585),
    3: (30.127, 3.33, 56.817194),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -0.00012982, 0.0, -4.9704e-06, 0.0, 3.8381e-10, 0.0, 2.4522e-10, 0.0, -2.2912e-11, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -5.8531e-05, 0.0, -7.5738e-06, 0.0, 9.5197e-08, 0.0, -1.598e-09, 0.0, -1.8443e-11, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.00059265, 0.00043632, -0.00010846, 1.3666e-05, 3.1081e-07, -2.1365e-07, -2.3347e-09, 2.6723e-09, 7.3762e-11, -2.6069e-11, 9.2398e-15, 1.2168e-14, 2.4066e-15, 3.4684e-16),
    10: (0.0, -0.0006068, 0.00025933, -3.8924e-05, -1.615e-06, 1.2843e-07, 2.3579e-07, -3.7015e-08, 7.8901e-11, 2.5994e-10, -1.1886e-11, -1.9542e-14, 2.3598e-16, -1.0241e-17, -5.0599e-18),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-22.717, 3.3, 1.834),  # 1
        (-37.495, 0.1, None),
        (104.662, 4.5, 1.48749),
        (-30.222, d4, None),
        (13.815, 1.75, 1.84666),  # 5
        (11.971, 1.95, None),
        (-71.35, 6.65, 1.48749),
        (-10.889, d8, None),
        (-35.987, 3.823, 1.5834),
        (-15.62, 1.64, None),  # 10
        (-10.902, 0.8, 1.8042),
        (-71123.744, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721643A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
