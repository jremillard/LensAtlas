"""Endoscope objective, 6 elements, 0.72 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.036  # no value depends on it
DISTANCE = 9.97112  # of the object

ASPHERES = {  # surface: K, A4, A6
    11: (-0.2002, 0.78395, 0.35616),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.736, 0.3, 1.883),  # 1
    (1.231, 0.2, None),
    (1.126, 0.3, 1.72916),
    (0.356, 0.3, None),
    (INF, 0.03, None),  # 5
    (5.881, 0.5, 1.755),
    (-0.683, 0.26, None),
    (2.772, 0.5, 1.92286),
    (0.7, 0.8, 1.72916),
    (-1.176, 0.15, 1.5201),  # 10
    (-0.834, 0.545177, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5828498A/embodiment-23")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
