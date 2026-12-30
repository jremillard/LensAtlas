"""Projection lens for a television tube, 78.0278 mm, F/1.012. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.977921, 1.05381e-06, -2.94018e-09, 1.24525e-12, -1.75007e-16),
    2: (-5.861024, 1.86947e-07, -8.9431e-10, 6.59977e-13, -1.34961e-16),
    3: (12.982876, 9.3304e-07, 5.17732e-10, 5.81935e-14, -1.13694e-16),
    4: (-9.763245, 1.19932e-07, 1.77207e-10, 1.32072e-13, -7.52111e-17),
    7: (-3.887679, -3.47931e-06, -9.10467e-10, 1.18679e-12, -2.28174e-16),
    8: (-2.882595, -2.33934e-06, -5.71079e-10, 1.185e-12, -1.69237e-16),
    11: (-0.460713, 0.0, 0.0, 0.0, 0.0),
    12: (-0.15, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (75.6702, 5.17, 1.492),  # 1
    (85.1557, 16.506, None),
    (-587.5936, 6.17, 1.492),
    (-296.0681, 0.1, None),
    (69.1831, 22.04, 1.517),  # 5
    (-165.8506, 12.5647, None),
    (85.8328, 4.0, 1.492),
    (67.7547, 4.478, None),
    (370.7782, 11.72, 1.517),
    (-91.4903, 26.6999, None),  # 10
    (-35.8282, 4.1, 1.492),
    (-43.0, 10.0, 1.423),
    (INF, 13.1, 1.551),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5440429A/table-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
