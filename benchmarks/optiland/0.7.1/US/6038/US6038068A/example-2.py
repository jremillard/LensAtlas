"""US6038068A, example 2: lens for the prime focus of an 8.2 m telescope. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.00835, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.2973e-09, 8.2569e-15, -2.0542e-19, 1.1832e-23),
    9: (0.0, 3.0425e-09, 6.5526e-15, -9.2017e-20, 9.3266e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-30000.0, -14139.51204, "mirror"),  # 1
    (-374.63855, -56.0, 1.51633),
    (-371.45054, -444.06776, None),
    (-4250.21858, -16.0, 1.51633),
    (-241.35951, -104.103, None),  # 5
    (INF, -15.0, 1.589206),
    (-900.0, -30.0, 1.589129),
    (INF, -10.0, None),
    (-313.20291, -46.0, 1.569069),
    (1160.8609, -165.0, None),  # 10
    (INF, -15.0, 1.51633),
    (INF, -0.9597322, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038068A/example-2")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
