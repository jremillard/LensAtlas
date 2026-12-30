"""Projection lens for a television tube, 142.7 mm, F/1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2987.261  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-10.8628, 1.23e-08, -7.304e-12, -2.043e-16, 7.12e-20),
    4: (7.4604, 1.244e-07, -6.464e-12, 5.917e-16, -7.741e-20),
    7: (2.5481, -6.974e-08, 1.782e-12, -5.095e-15, 8.943e-19),
    8: (0.3882, -1.54e-07, 1.339e-12, -1.877e-15, 7.944e-19),
    9: (-9.1949, -8.615e-07, 1.643e-10, -2.323e-13, 6.802e-17),
    10: (30.0, -9.108e-07, 1.219e-10, -2.194e-13, 6.44e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (142.442, 15.428, 1.5891),  # 1
    (302.415, 10.548, None),
    (1931.9, 2.444, 1.492),
    (243.67, 53.723, None),
    (155.225, 31.801, 1.5891),  # 5
    (-323.156, 0.414, None),
    (214.78, 18.353, 1.492),
    (1573.431, 57.479, None),
    (210.009, 11.288, 1.492),
    (1020.261, 21.835, None),  # 10
    (-67.039, 5.688, 1.62),
    (INF, 11.0, 1.3997),
    (INF, 11.0, 1.5374),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-10")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f0_over_f1"] = None  # this program cannot calculate it
out["f2_over_f45"] = None  # this program cannot calculate it
print(json.dumps(out))
