"""Infrared projection lens of three plastic lenses, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.0606, 0.24381, -44.288, 921.07, -11087.0, 67598.0, -189060.0, 187120.0),
    3: (-0.14113, 0.65441, -5.4653, 25.031, -54.529, 150.06, -1041.6, 2851.9),
    4: (-0.80249, 1.7799, -10.137, 104.54, -495.48, 1370.1, -2312.9, 2568.9),
    5: (-1.1312, 0.12642, -2.091, 10.891, -32.261, 44.222, -24.144, 3.2783),
    6: (-12.935, 0.25109, -0.31549, 0.051997, 0.25555, -0.19441, 0.044594, -0.0014533),
    7: (1.8657, -0.2581, 1.0357, -1.7543, 1.5195, -0.68059, 0.19464, -0.040306),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.111, None),  # 1
    (-1.471, 0.474, 1.6186),
    (-0.565, 0.293, None),
    (-0.28, 0.308, 1.6186),
    (-0.427, 0.032, None),  # 5
    (2.404, 1.063, 1.6186),
    (-2.597, 0.715, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-6")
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
