"""Blu-ray type disc lens with corrector, 3 elements, NA 0.85, 410 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.41  # um
STOP = 5
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.092373, 0.00164522, 0.00165341, 0.00237202, -0.000831718, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.107492, 0.000113991, 7.56886e-05, 9.61254e-07, 4.53347e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.4868, 0.0036861, -0.000131835, 0.00188556, -0.00309584, 0.00219847, -0.000588395, -8.40131e-05, 4.34856e-05, -1.46533e-06),
    7: (0.0, 0.103679, -0.190848, -0.0926785, 0.287996, 0.195929, -0.393015, -0.000208769, 0.0568055, -0.00011778),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.43233, 1.0, 1.52957),  # 1
    (4.96737, 3.98, None),
    (-37.75778, 1.0, 1.52957),
    (-5.07138, 5.0, None),
    (INF, 0.0, None),  # 5
    (1.4792, 2.3, 1.852),
    (28.0979, 0.44, None),
    (INF, 0.1, 1.62),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7038995B2/table-1")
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
out["objective"] = focal_length(build(ROWS[5:7], first=6))
print(json.dumps(out))
