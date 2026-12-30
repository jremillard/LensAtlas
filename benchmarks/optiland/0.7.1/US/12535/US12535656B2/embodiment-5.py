"""Infrared projection lens of three plastic lenses, f/2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-62.917, 0.064279, -1.6275, 10.685, -36.3, 62.104, -44.027),
    3: (1.6878, 0.014099, -0.16561, 0.42693, -0.49321, 0.225, 0.001217),
    4: (-0.80481, -0.04375, -0.16544, 0.83181, -1.5902, 1.4444, -0.44742),
    5: (-1.0305, 0.009021, -0.07117, 0.112, -0.09961, 0.042574, -0.00646),
    6: (-8.6108, 0.040435, -0.01306, 0.000449, 0.0008, -0.00019, 1.23e-05),
    7: (31.033, -0.03859, 0.035099, -0.01786, 0.004891, -0.00069, 3.83e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.126, None),  # 1
    (-9.775, 1.003, 1.6186),
    (-1.977, 0.662, None),
    (-0.684, 0.88, 1.6186),
    (-1.031, 0.033, None),  # 5
    (3.553, 1.469, 1.6186),
    (-17.987, 2.063, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-5")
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
