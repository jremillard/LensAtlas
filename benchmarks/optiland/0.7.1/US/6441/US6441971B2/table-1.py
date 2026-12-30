"""Compact digital camera lens, one glass and two plastic lenses, f = 4.2 mm, f/2.5, front lens of SK16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.06370215, -0.016150584, 0.039375843, -0.026321689),
    5: (-19.09159, 0.0, 0.0, 0.0, 0.0),
    6: (-4.613664, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.012203864, -0.0026530826, 0.00030428755, -4.7006906e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -3.28937e-05, None),  # 1
    (1.883689, 0.8158032, 1.62041),
    (3.045904, 0.6753982, None),
    (3.566412, 0.6999804, 1.4917),
    (2.083898, 0.4980362, None),  # 5
    (1.590613, 1.164754, 1.4917),
    (3.246891, 0.3960773, None),
    (INF, 0.55, 1.523),
    (INF, 0.5, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6441971B2/table-1")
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
