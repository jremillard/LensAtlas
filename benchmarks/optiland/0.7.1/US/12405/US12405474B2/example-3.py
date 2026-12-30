"""Headset eyepiece, 3 elements, 16.03 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.8  # no value depends on it
DISTANCE = -2000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.46505e-07, -7.96364e-08, -6.5931e-10, 0.0),
    3: (0.0, 2.29647e-05, -3.00982e-08, 0.0, 0.0),
    5: (-5.6676, -1.39953e-05, 2.42032e-08, -4.77856e-11, 4.84425e-14),
    7: (0.0, 2.29647e-05, -3.00982e-08, 0.0, 0.0),
    9: (-5.6676, -1.39953e-05, 2.42032e-08, -4.77856e-11, 4.84425e-14),
    10: (0.0, -0.000314198, 2.11563e-06, -5.53991e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 14.0, None),  # 1
    (-29.873, 2.0, 1.492),
    (-48.736, 1.59, None),
    (INF, 6.04, 1.544),
    (-34.597, -6.04, "mirror"),  # 5
    (INF, -1.59, None),
    (-48.736, 1.59, "mirror"),
    (INF, 6.04, 1.544),
    (-34.597, 2.5, 1.642),
    (45.784, 1.31, None),  # 10
    (INF, 0.7, 1.5168),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12405474B2/example-3")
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
