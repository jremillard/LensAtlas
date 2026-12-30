"""Camera lens with an inserted wide-angle converter, 24.7 mm f/8.2, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14
    1: (11.78462,),
    2: (13.85936,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (7982.0, 0.0005551, -0.0003602, 6.661e-05, -4.622e-06),
    13: (-0.1269, 4.823e-06, -7.972e-06, 4.476e-07, -9.964e-09),
    14: (-0.00632, 4.925e-06, 6.883e-08, 1.205e-10, -4.261e-11),
}  # fmt: skip


def rows(d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (9.2903, 2.07, 1.734),  # 1
        (19.7036, 0.85, None),
        (-24.949, 0.8, 1.84666),
        (38.5, 1.54, None),
        (28.794, 1.69, 1.8045),  # 5
        (-24.031, 0.5, None),
        (INF, 0.5, None),
        (INF, 0.61, None),
        (-25.561, 1.21, 1.883),
        (-8.3613, 0.1, None),  # 10
        (-9.8506, 0.8, 1.585),
        (239.975, 4.03, None),
        (-5.356, 0.8, 1.49154),
        (-8.271, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513042A/table-4b")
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
