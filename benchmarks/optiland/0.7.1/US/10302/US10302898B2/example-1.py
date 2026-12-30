"""Camera lens, 12 elements, 34.931 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -9.12283e-06, -1.58128e-08, -1.05413e-11, -2.82868e-13),
    16: (0.0, -1.66769e-05, -6.76994e-09, -2.71954e-11, -6.87133e-14),
    19: (0.0, -1.34442e-05, 5.25316e-09, 0.0, 0.0),
    20: (0.0, 3.82463e-06, -1.24179e-08, 1.98894e-11, -5.89532e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (89.678, 2.5, 1.7236),  # 1
    (30.058, 24.27, None),
    (-31.127, 2.0, 1.7637),
    (48.439, 13.22, 1.7277),
    (-44.935, 0.3, None),  # 5
    (110.238, 9.21, 1.93),
    (-93.297, 0.3, None),
    (40.391, 8.45, 1.7299),
    (386.035, 1.28, None),
    (417.255, 1.6, 1.7249),  # 10
    (43.165, 7.69, None),
    (INF, 2.0, None),
    (39.348, 1.6, 1.93),
    (32.525, 13.33, None),
    (43.619, 4.31, 1.7308),  # 15
    (141.092, 4.34, None),
    (-32.155, 1.3, 1.8081),
    (119.706, 3.18, None),
    (69.704, 7.0, 1.7308),
    (-28.125, 3.49, None),  # 20
    (-40.91, 1.6, 1.93),
    (-99.981, 0.5, None),
    (-155.0, 4.54, 1.8074),
    (-46.877, 23.49, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302898B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
