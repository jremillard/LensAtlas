"""Miniature camera lens, 4 elements, 4.191 mm, f/2.88. Optiland 0.7.1.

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
    4: (9.2194, -0.01908, 0.037888, -0.10177, 0.16135, 0.0),
    5: (-0.24383, 0.13388, 0.014159, 0.0098725, 0.02117, 0.0),
    6: (-1.9189, 0.11315, 0.008993, -0.0037643, 0.006112, -0.0032633),
    7: (-0.337, 0.083504, 0.024135, -0.005177, -0.0030505, 0.00139),
    8: (-11.949, -0.022629, -0.0017377, 0.0016471, -0.00033214, -0.00018024),
    9: (-4.4249, -0.042296, 0.0093689, -0.0021952, 0.000215, -1.52e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.425, 1.1, 1.58313),  # 1
    (-9.128, 0.2, None),
    (INF, 0.2, None),
    (-3.207, 1.2, 1.5304),
    (-1.092, 0.34, None),  # 5
    (-0.726, 0.86, 1.583),
    (-1.524, 0.1, None),
    (2.538, 1.14, 1.5304),
    (2.712, 1.793271, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813099B2/example-1")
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
