"""Miniature camera lens with a fluid lens for focusing, 3.688 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.18  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.91572, -0.003857, 0.0011925, 0.0015434, -0.0010585, 0.0),
    7: (19.004, 0.0014293, 0.066467, -0.10545, -0.02101, 0.0),
    9: (-0.19422, -0.02567, -0.2352, 0.34025, -0.071481, 0.0),
    10: (-2.8233, -0.21793, 0.13119, -0.085911, 0.026341, 0.0006505),
    11: (-97.657, -0.062544, 0.030029, -0.0045729, -0.0002419, 5.366e-05),
    12: (-10.932, -0.069262, 0.016497, -0.0018007, -1.619e-05, 1.1347e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.51633),  # 1
    (INF, 0.4, 1.5151),
    (-9.17, 0.4, 1.333),
    (INF, 0.2, 1.51633),
    (INF, 0.5, None),  # 5
    (1.818, 1.0, 1.5318),
    (3.713, 0.25, None),
    (INF, 0.62, None),
    (-1.687, 1.22, 1.5318),
    (-0.9, 0.1, None),  # 10
    (6.8, 0.78, 1.583),
    (1.534, 1.646, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6891679B2/comparative-example")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
