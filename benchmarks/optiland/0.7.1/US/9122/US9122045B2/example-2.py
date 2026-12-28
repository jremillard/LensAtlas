"""US9122045B2/example-2: zoom lens, 15 elements, 1 to 1.7 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d16, d25, d29; F/4 is assumed, no result depends on it
    1: (1.0, 1.6, 1.038, 1.142, 0.147, 0.193, 0.018, -0.006136),
    2: (1.37, 4.0, 0.427, 0.906, 0.153, 0.713, 0.337, -0.008736),
    3: (1.7, 4.0, 0.167, 0.395, 0.353, 1.096, 0.522, -0.010216),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (-1.63029, 8.551e-02, 5.133e-01, -1.45894e+00, 1.97503e+00, -1.77169e+00, 2.13722e+00, -4.06832e+00, 5.37041e+00, -3.47115e+00, 3.4179e-01, 8.3814e-01, -4.3616e-01, 6.576e-02),
    2: (-77.785, -4.1274e-01, 6.3155e-01, 1.37253e+00, -4.66014e+00, 3.84963e+00, 2.4626e+00, -6.25998e+00, 2.85853e+00, 1.8605e-01, 2.57237e+00, -5.13418e+00, 3.28205e+00, -7.3421e-01),
}  # fmt: skip


def rows(d6, d11, d14, d16, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-2.891, 0.176, (1.491, 57.58)),  # 1: stop
        (-2.749, 0.053, None),
        (2.288, 0.073, (1.6204, 60.29)),
        (1.162, 0.536, None),
        (-1.959, 0.066, (1.5163, 64.14)),  # 5
        (3.856, d6, None),
        (4.49, 0.223, (1.8, 29.84)),
        (-7.906, 0.007, None),
        (3.298, 0.357, (1.834, 37.16)),
        (-2.681, 0.062, (1.8467, 23.78)),  # 10
        (32.701, d11, None),
        (-2.414, 0.057, (1.5955, 39.24)),
        (2.058, 0.312, (1.6779, 55.34)),
        (-2.572, d14, None),
        (2.047, 0.151, (1.7234, 37.95)),  # 15
        (12.135, d16, None),
        (-2.621, 0.111, (1.7174, 29.52)),
        (1.377, 0.146, None),
        (-57.873, 0.129, (1.7725, 49.6)),
        (-1.959, 0.063, None),  # 20
        (-0.982, 0.107, (1.6668, 33.05)),
        (1.587, 0.34, (1.6516, 58.55)),
        (-1.591, 0.204, None),
        (7.563, 0.188, (1.801, 34.97)),
        (-3.281, d25, None),  # 25
        (3.098, 0.235, (1.6204, 60.29)),
        (-3.914, 0.638, None),
        (INF, 1.034, (1.5163, 64.14)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9122045B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
