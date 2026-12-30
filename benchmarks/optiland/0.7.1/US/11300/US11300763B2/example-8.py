"""Telephoto lens, 21 elements, 390.15 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.4962e-09, -4.48946e-14, -9.10918e-18, 8.90247e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (217.301, 13.28, 1.59349),  # 1
    (-3954.67, 153.07, None),
    (123.739, 11.9, 1.43387),
    (-164.195, 0.28, None),
    (-159.815, 2.0, 1.85478),  # 5
    (196.442, 0.2, None),
    (91.799, 12.22, 1.43387),
    (-143.545, 0.2, None),
    (-151.037, 2.1, 1.8042),
    (686.188, 3.66, None),  # 10
    (70.494, 9.66, 1.43387),
    (-1026.781, 0.2, None),
    (74.99, 2.2, 1.5604),
    (42.795, 11.82, None),
    (INF, 11.42, None),  # 15
    (60.563, 5.77, 1.66305),
    (522.937, 4.4, None),
    (96.483, 4.0, 1.84666),
    (-496.627, 1.5, 1.79576),
    (38.172, 5.68, None),  # 20
    (99.376, 4.45, 1.84666),
    (-106.119, 1.1, 1.66368),
    (58.316, 2.94, None),
    (-153.332, 1.1, 1.74914),
    (73.206, 4.58, None),  # 25
    (34.594, 3.64, 1.497),
    (76.678, 1.18, None),
    (239.545, 1.1, 1.98493),
    (44.613, 4.78, 1.84666),
    (-375.542, 18.48, None),  # 30
    (-48.459, 1.1, 1.43875),
    (25.822, 11.79, 1.62004),
    (-267.592, 0.2, None),
    (61.776, 11.45, 1.6134),
    (-34.301, 1.1, 1.95906),  # 35
    (-117.04, 12.31, None),
    (-28.824, 1.1, 1.94595),
    (-42.636, 32.316296, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11300763B2/example-8")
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
