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
    4: (0.727756, -0.00132518, 0.0, 1.80317e-06, 1.29636e-07, -1.31328e-09, -8.80417e-11, -1.88673e-12, -3.01311e-14, -4.25894e-16),
    7: (-0.0321404, -0.0064055, 0.0, 2.42588e-06, 1.3486e-07, -5.85913e-09, -2.13561e-10, -4.67139e-12, -8.47291e-14, -1.38483e-15),
    8: (-1.33261, 0.00368391, 0.0, -5.94307e-06, -1.12697e-07, -2.86277e-09, -2.51163e-11, -8.08864e-12, 7.5048e-14, 1.04768e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.456, 8.33, 1.60311),  # 1
    (51.919, 3.17, None),
    (-83.159, 2.0, 1.84666),
    (53.357, 3.0, None),
    (44.786, 7.33, 1.63636),  # 5
    (-52.854, 25.91, None),
    (-16.932, 2.67, 1.492),
    (-19.318, 41.42, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-20")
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
