"""Small wide-angle projection lens f/2.8, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.062  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-10.1953, 0.11315, -0.038444, 0.0076267, 3.5348e-05, -0.00046155, 0.00011602, -1.0199e-05),
    2: (100.0002, 0.32052, -0.21275, 0.26765, -0.16027, -0.0027766, 0.049352, -0.015239),
    6: (-62.7585, 0.0033334, 0.0055444, -0.0011355, 0.0022652, -0.001516, 0.00068382, -0.00061948),
    7: (-2.9212, -0.0063743, 7.713e-05, 0.0030859, -0.0008795, 0.0014701, -0.0008002, 8.3962e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.601, 0.4265, 1.5351),  # 1
    (101.0876, 0.6491, None),
    (INF, 2.6348, 1.5168),
    (INF, 0.1391, None),
    (INF, 1.2536, None),  # 5
    (9.384, 1.2821, 1.5351),
    (-2.3465, 0.4794, None),
    (20.1827, 1.3155, 1.6385),
    (-3.5629, 2.511, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568714B2/embodiment-2")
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
out["image"] = focus(lens)
print(json.dumps(out))
