"""Zoom lens, 7 elements, 4.65 to 8.86 mm, f/2.88 to 4.08. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d15
    1: (7.51, 2.44, 1.444529),
    2: (3.91, 5.17, 1.443184),
    3: (2.02, 7.91, 1.433996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.1804, 0.00221207, 6.47021e-05, -5.03611e-06, 2.27215e-07),
    6: (0.315667, -0.0011716, -9.96037e-05, -9.51895e-06, -5.32423e-07),
    9: (0.0, 0.00407929, 0.000490436, -9.55969e-05, 1.901e-05),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (25.96, 1.2, 1.74013),  # 1
        (3.125, 1.61, None),
        (5.787, 1.7, 1.84666),
        (11.186, d4, None),
        (INF, 0.7, None),  # 5
        (4.0, 2.0, 1.7433),
        (-11.431, 0.2, None),
        (-27.218, 0.7, 1.83243),
        (4.828, 2.21, None),
        (44.071, 1.3, 1.622296),  # 10
        (-17.547, d11, None),
        (11.053, 1.6, 1.696797),
        (136.453, 1.25, None),
        (INF, 1.6, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6968128B2/embodiment-3")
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
