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
    3: (0.0297195, 0.00498558, 0.0, -1.11677e-06, -1.45536e-07, 4.08159e-09, 1.51845e-10, 3.38403e-12, 6.67456e-14, 1.27504e-15),
    7: (-0.078176, -0.00237403, 0.0, -7.21552e-07, -1.08063e-08, -1.17586e-10, -7.95713e-13, 2.52428e-15, 0.0, 5.23919e-18),
    8: (-1.09095, -5.34482e-05, -5.21884e-06, -5.28634e-06, -2.1052e-07, 5.27104e-10, 4.91287e-11, -1.10169e-11, -1.4002e-13, -7.29674e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.48, 8.33, 1.60311),  # 1
    (54.317, 3.24, None),
    (-50.564, 1.62, 1.84666),
    (74.154, 3.64, None),
    (70.278, 6.33, 1.62004),  # 5
    (-51.826, 21.77, None),
    (-16.427, 2.59, 1.492),
    (-24.45, 45.67, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-13")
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
