"""Two-lens camera lens, wide angle position, f = 28.81 mm, F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000428189, 4.26948e-05, -1.01596e-05, 3.50162e-07),
    5: (0.0, -0.000113785, 3.58426e-05, -3.2274e-06, 7.31344e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.8245, 2.508, 1.5187),  # 1
    (25.5, 0.3, None),
    (INF, 3.3692, None),
    (-7.2215696732, 1.7241, 1.49354),
    (-6.4470093226, 25.15, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6873473B2/example-3-wide")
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
out["bf"] = None  # this program cannot calculate it
out["lens_1_f"] = None  # this program cannot calculate it
out["lens_2_f"] = None  # this program cannot calculate it
print(json.dumps(out))
