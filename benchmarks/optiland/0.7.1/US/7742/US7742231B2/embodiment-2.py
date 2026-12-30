"""Zoom lens, 10 elements, 1 to 2.83 mm, f/3.77 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d23
    1: (0.0767, 0.879, 0.9999, 0.2309, 0.318524),
    2: (0.5401, 0.4156, 0.6574, 0.5734, 0.318545),
    3: (0.8798, 0.076, 0.3029, 0.9279, 0.318895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.0278342, 0.0977047, -0.446409, 0.633757),
    6: (0.0, 0.0116633, 0.108727, -0.509389, 0.758994),
    12: (0.0, -0.00011012, -0.74614, 4.74398, -10.5679),
    13: (0.0, 0.0708374, -0.794034, 5.05537, -11.4476),
    15: (0.0, -0.0274041, -0.106751, 1.10198, -2.367),
}  # fmt: skip


def rows(d6, d11, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (5.2491, 0.092, 1.92286),  # 1
        (1.2595, 0.205, None),
        (INF, 1.026, 1.83481),
        (INF, 0.044, None),
        (1.8659, 0.323, 1.76802),  # 5
        (-2.3926, d6, None),
        (26.5389, 0.073, 1.883),
        (1.0997, 0.133, None),
        (-1.5542, 0.066, 1.8042),
        (1.1627, 0.147, 1.92286),  # 10
        (6.73, d11, None),
        (1.8578, 0.223, 1.76802),
        (-3.7822, 0.135, None),
        (INF, d14, None),
        (1.6721, 0.327, 1.58313),  # 15
        (-0.827, 0.073, 1.90366),
        (-1.5102, d17, None),
        (3.0791, 0.073, 1.84666),
        (0.8358, 0.271, None),
        (1.3196, 0.324, 1.48749),  # 20
        (INF, 0.95, None),
        (INF, 0.126, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7742231B2/embodiment-2")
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
