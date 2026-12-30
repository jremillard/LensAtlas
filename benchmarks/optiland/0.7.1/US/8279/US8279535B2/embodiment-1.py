"""Wafer-level camera lens, 6 layers. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.76727, 0.17087, 0.13369, 0.182595, 0.46112, 0.0, 0.0),
    3: (22.07637, -0.02275, 0.23292, -1.01363, 1.840486, 0.0, 0.0),
    5: (0.0, -0.55893, 1.22802, -14.227, 44.90806, -50.3873, -85.0274),
    7: (7.00271, -0.07828, 0.08154, -0.13674, 0.09356, -0.03135, 0.00411),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.827401599, 0.28, 1.515),  # 1
    (INF, 0.5, 1.516),
    (INF, 0.025, 1.596),
    (2.60157704, 0.327522488, None),
    (-2.371180719, 0.189580412, 1.596),  # 5
    (INF, 0.9, 1.516),
    (INF, 0.38502141, 1.596),
    (25.44127032, 0.2, None),
    (INF, 0.5, 1.52),
    (INF, 0.049, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8279535B2/embodiment-1")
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
