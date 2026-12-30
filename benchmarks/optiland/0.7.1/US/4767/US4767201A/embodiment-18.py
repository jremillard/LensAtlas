"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (0.725553, -0.00189353, 0.0, 1.63112e-06, 1.2873e-07, -1.17176e-09, -8.02144e-11, -1.69432e-12, -2.66045e-14, -3.6944e-16),
    7: (-0.0303103, -0.00834305, 0.0, 2.10702e-06, 1.17386e-07, -5.4959e-09, -1.94141e-10, -4.16296e-12, -7.41826e-14, -1.19214e-15),
    8: (-1.31433, 0.00375089, 0.0, -5.87355e-06, -9.92e-08, -2.54945e-09, -2.21999e-11, -7.18024e-12, 6.5542e-14, 9.02696e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.113, 8.31, 1.60311),  # 1
    (52.142, 3.39, None),
    (-84.056, 2.03, 1.84666),
    (53.858, 3.05, None),
    (46.093, 7.46, 1.63636),  # 5
    (-54.212, 27.38, None),
    (-17.199, 2.71, 1.492),
    (-18.298, 39.82, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-18")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
