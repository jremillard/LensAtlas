"""Miniature camera lens, 2 elements, 2.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.73914, -0.0161356, -0.00566824, -0.0200846, 0.00820392),
    2: (-0.549064, -0.144417, 0.032051, -0.00439887, -3.1744e-05),
    3: (-1.0235265, -0.0363811, 0.0127095, -0.00360835, 0.000290231),
    4: (-0.627982, 0.162654, -0.0528833, 0.00610245, -0.000248354),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-22.1504, 2.0, 1.52876),  # 1
    (9.9568, 0.5251, None),
    (1.2576, 1.6, 1.52876),
    (13.1487, 1.98, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6842295B2/embodiment-2")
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
