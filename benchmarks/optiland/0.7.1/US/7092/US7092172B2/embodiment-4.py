"""Miniature camera lens, 4 elements, 4.9 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.35885, -0.0011794, 0.00053463, 0.0),
    2: (5.2264, 0.011141, 0.0010771, 0.0),
    4: (-2.0296, -0.030425, -0.0083232, -0.03768),
    5: (-41.823, 0.047941, -0.0154, 0.0),
    6: (19.967, 0.027582, -0.00017023, 0.0),
    7: (-6.1217, -0.027227, 0.0067906, 0.0),
    8: (-3.5486e+19, 0.0035355, -0.00011022, 0.0),
    9: (-593180000.0, -0.0067287, -0.00076835, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.82, 1.22, 1.5831),  # 1
    (4.06, 0.23, None),
    (INF, 0.4, None),
    (-2.28, 0.5, 1.5839),
    (-7.13, 0.11, None),  # 5
    (-7.16, 0.87, 1.8061),
    (-2.79, 0.1, None),
    (300.0, 1.5, 1.5091),
    (-247.18, 1.73, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7092172B2/embodiment-4")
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
