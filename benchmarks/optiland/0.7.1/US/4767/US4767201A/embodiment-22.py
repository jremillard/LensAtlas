"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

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
    5: (-0.171074, 4.92612e-05, 0.0, -4.88022e-06, -2.39993e-08, -7.78213e-10, -7.49195e-12, -6.60661e-14, -5.33783e-16, -3.81073e-18),
    9: (-0.225565, -0.000276275, 0.0, 5.53218e-07, -1.45347e-08, -1.9801e-10, -3.50886e-12, -4.5255e-14, 0.0, -5.55003e-18),
    10: (-0.313835, 0.00210215, 0.0, 1.53184e-06, 0.0, -3.92676e-10, 0.0, -7.08901e-13, 0.0, -3.34634e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.338, 8.33, 1.58913),  # 1
    (47.542, 3.23, None),
    (-63.764, 1.67, 1.84666),
    (60.832, 0.81, None),
    (92.977, 2.67, 1.492),  # 5
    (1212.959, 0.33, None),
    (74.073, 6.17, 1.69895),
    (-48.011, 21.79, None),
    (-15.396, 2.67, 1.492),
    (-22.856, 46.58, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-22")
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
