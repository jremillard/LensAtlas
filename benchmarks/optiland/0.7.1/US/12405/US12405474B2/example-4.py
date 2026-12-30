"""Headset eyepiece, 2 elements, 21.09 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -2000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.55719, -3.7581e-06, -1.18256e-08, -1.19864e-11, 0.0),
    3: (0.0, 6.66609e-06, -2.61379e-09, 0.0, 0.0),
    4: (0.0, 6.50527e-07, 0.0, 0.0, 0.0),
    5: (-5.55719, -8.32895e-06, 7.90557e-09, -7.9573e-12, 4.08906e-15),
    6: (0.0, 6.50527e-07, 0.0, 0.0, 0.0),
    7: (0.0, 6.66609e-06, -2.61379e-09, 0.0, 0.0),
    8: (0.0, 6.50527e-07, 0.0, 0.0, 0.0),
    9: (-5.55719, -8.32895e-06, 7.90557e-09, -7.9573e-12, 4.08906e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.0, None),  # 1
    (-36.1989, 4.0, 1.68),
    (-60.519, 2.21, None),
    (-111.765, 8.5, 1.544),
    (-42.395, -8.5, "mirror"),  # 5
    (-111.765, -2.21, None),
    (-60.519, 2.21, "mirror"),
    (-111.765, 8.5, 1.544),
    (-42.395, 4.59, None),
    (INF, 0.7, 1.5168),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12405474B2/example-4")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
