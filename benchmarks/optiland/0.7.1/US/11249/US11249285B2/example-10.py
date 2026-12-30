"""Camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00059809, 4.1441e-05, -2.1599e-07, 1.7352e-07),
    7: (0.0, 0.00086123, 0.00012398, -1.5108e-06, 4.8596e-07),
    10: (-3.47412, -0.00070013, 4.1364e-05, -1.3516e-06, 7.821e-09),
    11: (-0.37462, 0.00025236, -2.2811e-05, 8.7553e-07, -7.9318e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.42, 2.16, 1.51633),  # 1
    (3.272, 2.67, None),
    (-4.48, 2.96, 1.816),
    (-6.267, 0.2, None),
    (INF, 0.1, None),  # 5
    (7.179, 2.2, 1.80809),
    (-74.076, 0.32, None),
    (-21.777, 1.2, 1.95906),
    (8.121, 0.1, None),
    (6.818, 3.66, 1.59522),  # 10
    (-5.072, 7.92, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-10")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
