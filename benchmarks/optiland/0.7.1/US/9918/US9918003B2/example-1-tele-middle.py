"""Camera lens, 6 elements, 10.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (3.23218, -0.0003054, 4.53521e-05),
    2: (-90.0, 0.00015913, 5.15981e-05),
    3: (-1.64767, 0.00227739, -6.09668e-06),
    4: (-7.5114, 0.000283658, 7.4196e-05),
    5: (8.775, 0.000190647, 0.000709546),
    6: (7.06211, -0.0012988, 0.000654962),
    8: (-0.769118, -0.00153255, -0.000123634),
    9: (-0.982229, 0.00025172, -0.000195089),
    10: (-4.3931, 0.00205043, -1.72957e-05),
    11: (30.4604, 0.000928199, -0.000181115),
    12: (5.49088, -0.00118023, 3.4333e-05),
    13: (2.34608, -0.00333103, 0.000161864),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14.915, 1.3, 1.62041),  # 1
    (69.09, 2.67, None),
    (5.672, 1.4, 1.5924),
    (-7.487, 0.5, None),
    (-9.447, 0.8, 1.80518),  # 5
    (-22.1, 0.1, None),
    (INF, 0.1, None),
    (3.929, 1.2, 1.64),
    (2.484, 3.48, None),
    (6.037, 1.8, 1.5924),  # 10
    (21.097, 0.5, None),
    (13.374, 1.0, 1.84666),
    (6.94, 3.065559, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-1-tele-middle")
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
