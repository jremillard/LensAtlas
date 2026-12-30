"""Miniature camera lens, 4 elements, 4.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (9.3136, -0.034448, 0.050893, -0.15307, 0.16175, 0.0),
    5: (-0.43108, 0.12203, -0.014423, 0.013706, 0.0093593, 0.0),
    6: (-2.0012, 0.11227, 0.0022808, -0.0086485, 0.0075561, -0.0020784),
    7: (-0.63135, 0.086765, 0.020515, -0.0088726, -0.0017046, 0.0010461),
    8: (-10.555, -0.024045, -0.0018158, 0.0016815, -0.00032175, -0.00017803),
    9: (-4.8737, -0.042339, 0.009328, -0.0022008, 0.00021697, -1.49e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.917, 1.1, 1.51633),  # 1
    (-8.052, 0.2, None),
    (INF, 0.2, None),
    (-3.422, 1.2, 1.5304),
    (-1.083, 0.31, None),  # 5
    (-0.732, 0.86, 1.583),
    (-1.527, 0.1, None),
    (2.426, 1.07, 1.5304),
    (2.322, 1.787924, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813099B2/example-2")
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
