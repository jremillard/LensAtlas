"""Wide-angle lens, 5 elements, 0.96 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.1252826, -0.08834606, 0.02562461, -0.003969624, 0.0003241312, -1.096162e-05),
    4: (-0.07111143, 0.2558687, -0.097454, -0.01744333, 0.01055979, -0.001256678, 0.0),
    5: (-4.700081e-08, 0.1027121, -0.03097525, 0.03441519, -0.01833207, 0.002908028, 0.0),
    6: (0.0, 0.0551962, 0.02061782, -0.01329832, 0.008279252, 0.0, 0.0),
    10: (22.5, -0.07584138, -0.08866601, 0.05822607, -0.04587047, 0.0, 0.0),
    11: (0.0, -0.03674875, -0.04982746, 0.02066963, -0.005845123, 0.0007998377, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.0909, 1.0, 1.744),  # 1
    (2.904, 2.7962, None),
    (28.0, 0.5, 1.535),
    (1.8, 0.6288, None),
    (7.6889, 1.9698, 1.661),  # 5
    (-130.3722, 1.0471, None),
    (INF, 0.286, None),
    (2.167, 1.9165, 1.55),
    (-1.8443, 0.05, None),
    (10.392, 0.5857, 1.661),  # 10
    (6.4423, 0.3301, None),
    (INF, 0.61, 1.517),
    (INF, 1.251, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10656378B2/example-4")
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
