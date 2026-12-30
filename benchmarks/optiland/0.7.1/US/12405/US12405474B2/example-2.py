"""Headset eyepiece, 3 elements, 17.51 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.88  # no value depends on it
DISTANCE = -2000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.94169e-05, 4.86428e-08, -2.17267e-10, 0.0),
    4: (0.0, 2.05745e-05, -6.92001e-08, 0.0, 0.0),
    5: (-16.3982, -6.66421e-06, 2.06294e-08, -7.47409e-11, 4.55146e-14),
    6: (0.0, 2.05745e-05, -6.92001e-08, 0.0, 0.0),
    8: (0.0, 2.05745e-05, -6.92001e-08, 0.0, 0.0),
    9: (-16.3982, -6.66421e-06, 2.06294e-08, -7.47409e-11, 4.55146e-14),
    10: (0.0, -5.94358e-05, 1.30329e-07, -1.52999e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 13.0, None),  # 1
    (-126.777, 2.0, 1.635),
    (INF, 2.58, None),
    (142.148, 7.13, 1.544),
    (-58.915, -7.13, "mirror"),  # 5
    (142.148, -2.58, None),
    (INF, 2.58, "mirror"),
    (142.148, 7.13, 1.544),
    (-58.915, 2.5, 1.607),
    (933.545, 1.84, None),  # 10
    (INF, 0.7, 1.5168),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12405474B2/example-2")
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
