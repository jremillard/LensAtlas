"""Camera lens, 7 elements, 17.2 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.86  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -0.00184389, -0.000116302, 4.41572e-06, 1.25231e-07, -7.95831e-09, 0.0),
    10: (0.0, -0.00102522, -0.000131968, 8.52375e-06, -9.50218e-08, -2.02084e-09, 0.0),
    11: (0.0, 0.00516315, -0.000354315, 2.68121e-05, -1.19044e-06, 2.36728e-08, 0.0),
    12: (0.0, 0.00170854, -8.20838e-05, 4.87853e-06, -1.77527e-07, 2.49283e-09, 0.0),
    13: (-9.97557, -0.00135719, 1.42774e-05, 8.1911e-07, -4.84714e-08, 9.59127e-10, -6.48919e-12),
    14: (-20.8501, -0.000941503, -1.72682e-05, 1.41035e-06, -4.48295e-08, 6.50318e-10, -3.78611e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.535, 1.78, 1.72916),  # 1
    (54.576, 1.59, None),
    (1116.973, 0.5, 1.76182),
    (15.804, 1.18, None),
    (INF, 1.0, None),  # 5
    (-16.891, 0.5, 1.6398),
    (5.764, 2.04, 1.90043),
    (-19.006, 0.33, None),
    (9.018, 0.55, 1.6155),
    (6.674, 2.94, None),  # 10
    (-4.712, 1.8, 1.6707),
    (-6.144, 0.16, None),
    (8.031, 1.93, 1.5311),
    (10.796, 5.219045, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12256135B2/example-2")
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
