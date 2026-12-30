"""Blu-ray type disc lens with corrector, 4 elements, NA 0.85, 410 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.41  # um
STOP = 6
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-133.362033, 0.00697609, 0.000663479, -0.000666027, 0.000319109, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.4868, 0.0036861, -0.000131835, 0.00188556, -0.00309584, 0.00219847, -0.000588395, -8.40131e-05, 4.34856e-05, -1.46533e-06),
    8: (0.0, 0.103679, -0.190848, -0.0926785, 0.287996, 0.195929, -0.393015, -0.000208769, 0.0568055, -0.00011778),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-69.45929, 1.0, 1.52957),  # 1
    (3.34632, 3.49, None),
    (23.48087, 1.0, 1.80304),
    (6.70534, 1.5, 1.52957),
    (-5.37954, 5.0, None),  # 5
    (INF, 0.0, None),
    (1.4792, 2.3, 1.852),
    (28.0979, 0.44, None),
    (INF, 0.1, 1.62),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7038995B2/table-5")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["objective"] = focal_length(build(ROWS[6:8], first=7))
print(json.dumps(out))
