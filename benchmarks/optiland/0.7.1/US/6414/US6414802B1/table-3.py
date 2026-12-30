"""Compact plastic camera lens, f = 10 mm, F/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.01918, -0.001186, 0.000194, 2.4289e-06),
    3: (0.0, -0.011463, -0.000298, -5.0005e-05, -3.0879e-05),
    5: (0.0, 0.027499, -0.001863, 0.000268, 2.1667e-05),
    6: (0.0, 0.016636, -0.001448, 0.000153, -1.0934e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.668669, 2.400985, 1.492403),  # 1
    (-5.645963, 0.4329, None),
    (3.787009, 3.639209, 1.492403),
    (-3.143441, 0.721, None),
    (-2.452537, 1.551295, 1.595772),  # 5
    (-42.455643, 5.0, None),
    (15.018072, 2.0, 1.519039),
    (-12.712902, 3.861206, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414802B1/table-3")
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
