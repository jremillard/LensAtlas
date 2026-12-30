"""Miniature camera lens, 3 elements, 3.83 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.094243, 0.019381, 0.017716, 0.014934, 0.096496, -0.18217, 0.14795),
    2: (5.6819, -0.023359, 0.42012, -1.5779, 1.2834, 3.544, 0.0),
    4: (1.421, -0.08814, 0.25885, -0.47383, -1.2581, 2.3552, 0.0),
    5: (-1.9317, -0.13781, 0.097245, -0.056871, 0.010997, 0.00089689, 0.0),
    6: (-1.5558, 0.098221, -0.019298, 0.00027987, 0.00023423, 0.00013779, -4.5924e-05),
    7: (-49.9, -0.075642, 0.025434, -0.0056435, 0.00053321, 8.9126e-05, -2.353e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.131, 0.84, 1.5318),  # 1
    (2.487, 0.11, None),
    (INF, 0.47, None),
    (-1.091, 0.86, 1.5318),
    (-0.862, 0.43, None),  # 5
    (-2.089, 0.7, 1.583),
    (42.471, 0.4, None),
    (INF, 0.09, 1.7415),
    (INF, 0.557021, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7218461B2/example-7")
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
