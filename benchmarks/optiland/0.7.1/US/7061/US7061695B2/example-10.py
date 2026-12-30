"""Camera lens, 3 elements, 6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (19.20642, -0.0070615316, -0.0049871689, -0.0050968902, -0.0015398137, 0.0, 0.0, 0.0),
    6: (0.0, 0.028273501, 0.043970671, -0.13390053, 0.26369506, -0.21986646, 0.061393227, 0.0),
    7: (0.0, 0.044335164, -0.002864521, 0.01571244, -0.0063562225, 0.0009982486, 6.6647972e-06, 0.0),
    10: (0.0, -0.012698182, 0.00078047612, -7.4700454e-05, 2.3005797e-06, 5.1324328e-09, 1.1217011e-09, 9.3302613e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (1.88232, 1.312, 1.53),
    (6.47514, 0.173, None),
    (INF, 0.076, None),
    (INF, 0.834, None),  # 5
    (-1.26752, 0.79, 1.583),
    (-1.82725, -0.367, None),
    (INF, 0.463, None),
    (9.20618, 2.022, 1.53),
    (11.13405, 1.453, None),  # 10
    (INF, 0.3, 1.523),
    (INF, 0.025, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061695B2/example-10")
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
