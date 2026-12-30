"""Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, third four-mirror example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.62  # no value depends on it
DISTANCE = 157.323  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -2.658427906934e-09, 1.609647797197e-13, -1.347001379159e-17, 1.095494290976e-21, -6.988103428614e-26, 3.015617933325e-30, -7.294695680611e-35),
    2: (0.42587, -1.052336435148e-07, 4.401725405392e-09, -6.625792430788e-12, 1.733567859893e-14, -1.726773286631e-17, 3.105239842147e-21, 1.413905328328e-23),
    3: (-0.22289, -2.231615839053e-10, 7.276856317415e-13, -2.110999066024e-16, 3.461628704008e-20, -3.545058575841e-24, 2.013482077954e-28, -4.534659523936e-33),
    4: (-22.088, -4.301249019964e-07, 2.528441055646e-07, -1.644836352646e-09, 7.874009569371e-12, -1.745099678309e-14, -9.338577639994e-17, 8.907790150107e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-122.701, -82.6, "mirror"),  # 1
    (-31.832, 267.167, "mirror"),
    (-191.926, -144.556, "mirror"),
    (37.768, 7415.136, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10309907B2/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
