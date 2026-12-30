"""Projection lens for a television tube, 85.7 mm, F/1.05. Optiland 0.7.1.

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
DISTANCE = 1046.94  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.559922, -2.23052e-07, -2.78479e-10, 2.41274e-13, -7.3914e-17),
    4: (0.628784, 2.7176e-07, -6.81491e-11, 2.63547e-13, -3.51497e-17),
    11: (5.125409, 1.73316e-07, 8.91542e-10, 2.62521e-13, 6.68171e-17),
    12: (-2.94098, -1.35126e-07, 1.43807e-10, 7.21082e-13, -2.2307e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (160.0, 6.61, 1.58913),  # 1
    (247.6416, 0.22, None),
    (77.35043, 6.63, 1.49197),
    (137.85712, 15.2, None),
    (200.0, 3.8, 1.62004),  # 5
    (98.23767, 5.27, None),
    (75.00398, 13.86, 1.58913),
    (-2262.5386, 3.5, None),
    (1636.06476, 9.9, 1.5168),
    (-109.13813, 15.25, None),  # 10
    (-111.94447, 6.53, 1.49197),
    (-67.33752, 27.18, None),
    (-40.6764, 4.5, 1.62004),
    (-44.71298, 7.1, 1.425),
    (INF, 14.1, 1.53738),  # 15
    (-350.0, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5148320A/table-b4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
