"""Optical disc lens or collimator, 3 elements, 3.7663 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 635.0  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.46139, 0.0023403, -0.0039142, 0.0020874, -0.00024172, 0.0, -4.541e-05, 0.0, 4.608e-06),
    3: (-0.83962, 0.0, 0.0044559, 0.0, 0.0002384, 0.0, 6.6596e-06, 0.0, -7.7995e-06),
    4: (-17.696, 0.0, 0.009968, 0.0, -0.0044437, 0.0, 0.00092652, 0.0, -8.1284e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.531, 1.7, 1.49005),  # 1
    (-13.265, 5.0, None),
    (2.062, 2.6, 1.49005),
    (-5.078, 1.61, None),
    (INF, 0.6, 1.58),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5757758A/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["f12"] = focal_length(build(ROWS[0:2], first=1))
out["f34"] = focal_length(build(ROWS[2:4], first=3))
print(json.dumps(out))
