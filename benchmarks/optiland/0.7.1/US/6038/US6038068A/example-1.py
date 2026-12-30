"""US6038068A, example 1: lens for the prime focus of an 8.2 m telescope. Optiland 0.7.1.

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
    5: (0.0, 1.0857e-09, 2.7514e-15, -8.5727e-20, 4.5254e-24),
    9: (0.0, 2.0723e-09, 2.0978e-16, 5.1666e-19, -3.6646e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-30000.0, -14127.0, "mirror"),  # 1
    (-388.46602, -56.0, 1.51633),
    (-390.02138, -428.4, None),
    (-1158.43358, -16.0, 1.51633),
    (-251.2713, -144.3, None),  # 5
    (956.0, -14.0, 1.567322),
    (INF, -30.0, 1.569069),
    (1000.0, -10.0, None),
    (-331.43254, -41.0, 1.51633),
    (1890.05289, -165.0, None),  # 10
    (INF, -15.0, 1.51633),
    (INF, -1.00006, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038068A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
