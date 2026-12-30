"""Compact camera lens of three plastic lenses, f/3.4, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1085, 0.5752, -0.9986, 73.37, 2948.0),
    2: (10.41, 4.517, -316.3, -3377.0, 360500.0),
    5: (0.554, 5.756, -572.8, 48760.0, -1973000.0),
    6: (-0.2358, 8.365, 0.737, 100.6, -1699.0),
    7: (28.37, 0.08284, -0.8029, 3.318, -29.8),
    8: (25.13, -5.31, 13.91, -22.37, 41.14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.296, 0.279, 1.525),  # 1
    (0.738, 0.0129, None),
    (INF, 0.0107, None),
    (INF, 0.0665, None),
    (-0.257, 0.2253, 1.525),  # 5
    (-0.363, 0.0215, None),
    (2.596, 0.2682, 1.525),
    (5.926, 0.0509, None),
    (INF, 0.1073, 1.5),
    (INF, 0.2146, None),  # 10
    (INF, -0.002491777, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980372B1/embodiment-3")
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
out["image"] = focus(lens)
print(json.dumps(out))
