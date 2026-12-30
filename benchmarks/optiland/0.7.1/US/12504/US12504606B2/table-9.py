"""Telephoto lens, 5 elements, 40 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.30772, 0.0002434049, 7.214033e-06, 5.593573e-07, -4.392295e-08, 2.605285e-09, -6.401144e-11),
    2: (0.0, 0.0005458166, 4.124386e-06, -8.694089e-07, 4.095448e-08, -1.287414e-09, 0.0),
    5: (2.01496, -0.0002825252, 1.76671e-05, -1.080132e-05, 7.913877e-07, -4.074319e-08, 0.0),
    7: (-3.88239, -0.0007946509, -2.850065e-05, 1.211878e-05, -4.177154e-07, -7.901091e-08, 8.393959e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.255, 2.3, 1.58913),  # 1
    (-22.62, 0.05, None),
    (-46.064, 0.7, 1.75519),
    (10.944, 2.163, None),
    (13.193, 2.121, 1.65037),  # 5
    (-7.921, 0.05, None),
    (-9.513, 0.517, 1.63492),
    (15.03, 0.632, None),
    (70.792, 0.8, 1.5441),
    (9.69, 23.0, None),  # 10
    (INF, 0.11, 1.5168),
    (INF, 0.424, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12504606B2/table-9")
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
