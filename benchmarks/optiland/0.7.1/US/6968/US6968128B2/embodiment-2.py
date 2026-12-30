"""Zoom lens, 7 elements, 4.65 to 8.86 mm, f/2.88 to 4.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (7.4, 1.89, 2.76, 1.307567),
    2: (3.81, 1.78, 5.74, 1.31504),
    3: (2.11, 1.98, 8.41, 1.315488),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.62957, 0.00523543, -4.56125e-05, 8.70345e-07, 1.10972e-07),
    6: (0.426982, -0.00165814, -0.00013017, -1.60072e-05, 5.41461e-07),
    9: (0.0, 0.00312173, 0.000255268, -6.6747e-05, 1.70497e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.41, 1.2, 1.74013),  # 1
        (2.907, 1.81, None),
        (5.519, 1.6, 1.84666),
        (9.477, d4, None),
        (INF, 0.59, None),  # 5
        (4.065, 2.0, 1.68707),
        (-13.092, 0.2, None),
        (48.205, 0.7, 1.83243),
        (4.471, d9, None),
        (43.811, 1.5, 1.48749),  # 10
        (-12.023, d11, None),
        (13.248, 1.5, 1.696797),
        (-446.589, 1.0, None),
        (INF, 2.61, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6968128B2/embodiment-2")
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
