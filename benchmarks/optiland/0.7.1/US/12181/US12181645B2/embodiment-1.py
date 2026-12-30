"""Infrared camera lens, 3 elements, 3.59 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.302, -0.025, 0.002413, -0.067, 0.13, -0.037),
    5: (-3.369, -0.183, 0.11, -0.062, 0.022, -1.669e-05),
    6: (-14.484, -0.055, 0.017, -0.001567, -0.001395, 0.0002954),
    7: (-9.291, -0.052, 0.015, -0.004022, 0.0004277, -1.258e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.08, None),  # 1
    (1.844, 1.0, 1.52),
    (12.751, 0.85, None),
    (-1.479, 0.93, 1.62),
    (-1.003, 0.06, None),  # 5
    (4.209, 0.726, 1.81),
    (1.595, 0.3, None),
    (INF, 0.3, 1.52),
    (INF, 0.58, None),
    (INF, 0.4, 1.52),  # 10
    (INF, 0.125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12181645B2/embodiment-1")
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
