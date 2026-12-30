"""Compact camera lens of three plastic lenses, f/3.4, embodiment 5. Optiland 0.7.1.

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
    1: (0.1493, 0.4282, 0.6175, -13.05, 4431.0),
    2: (9.585, 2.922, -140.9, 7790.0, -327400.0),
    5: (0.4477, 5.388, -352.5, 44690.0, -1992000.0),
    6: (-0.3852, 9.149, 3.84, 72.29, -2955.0),
    7: (27.23, 0.4776, -2.57, 6.475, -36.27),
    8: (-149.1, -5.198, 12.66, -6.554, -9.668),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.299, 0.2733, 1.525),  # 1
    (0.748, 0.0131, None),
    (INF, 0.0109, None),
    (INF, 0.0656, None),
    (-0.262, 0.2186, 1.525),  # 5
    (-0.362, 0.0219, None),
    (2.626, 0.2733, 1.525),
    (4.922, 0.0084, None),
    (INF, 0.1271, 1.5),
    (INF, 0.2542, None),  # 10
    (INF, -0.001709256, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980372B1/embodiment-5")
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
