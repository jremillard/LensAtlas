"""Laser scanning lens, 2 elements, 302 mm line. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -36.905  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    3: (-4.93579, -0.003362, -7.627e-06, -9.441e-10, 1.288e-13, 4.025e-17),
    4: (-5.4566, -0.002208, -6.858e-06, 3.508e-10, 4.27e-13, -3.714e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-18.678, 8.0, 1.51118),  # 1
    (-95.084, 18.69, None),
    (31.304, 8.0, 1.48457),
    (30.295, 169.1471, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5680244A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["h"] = None  # this program cannot calculate it
print(json.dumps(out))
