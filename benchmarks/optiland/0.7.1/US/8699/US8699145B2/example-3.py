"""Zoom lens, 7 elements, 4.399 to 12.331 mm, f/2.942 to 5.211. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d10, d15
    1: (1.1, 8.74, 2.3),
    2: (2.96, 3.133, 6.047),
    3: (1.096, 1.395, 9.649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (3.509335, 0.0002755611, 1.460797e-06, -1.05426e-08, 1.267022e-09, 0.0, 0.0, 0.0),
    4: (-0.09452414, 0.0001216176, 1.787719e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-36.69898, -0.001128726, -0.0001129927, -2.250614e-06, 8.683077e-07, 7.197789e-08, -3.320164e-09, 0.0),
    8: (84.46368, -0.002561455, -6.782921e-05, 7.884073e-06, 1.483586e-06, 0.0, 0.0, 0.0),
    12: (-0.7591143, 0.001692338, -9.205934e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-2.273233, -0.0001141013, -2.773267e-05, -1.349021e-05, -1.719046e-06, 0.0, 0.0, 0.0),
    15: (0.9138825, 0.002570563, 0.0003998257, -8.989558e-06, 1.032031e-05, 4.901501e-06, -5.200339e-07, -6.488491e-07),
    16: (-141.9108, -0.002588241, 0.0003250682, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (-84.01693, -0.00298794, 0.0002571922, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d10, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (41.675, 0.75, 1.7725),  # 1
        (12.107, 1.5, None),
        (20.834, 1.5, 1.585),
        (24.481, 1.0, None),
        (INF, 7.5, 1.713),  # 5
        (INF, d6, None),
        (16.655, 1.15, 1.585),
        (-28.017, 0.46, None),
        (-5.502, 0.58, 1.48749),
        (13.338, d10, None),  # 10
        (INF, 0.13, None),
        (2.99, 1.84, 1.497),
        (-10.902, 0.06, None),
        (6.639, 0.6, 1.6142),
        (3.257, d15, None),  # 15
        (-17.525, 0.8, 1.585),
        (-14.426, 0.37, None),
        (INF, 0.368, 1.51633),
        (INF, 5.2427, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8699145B2/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
