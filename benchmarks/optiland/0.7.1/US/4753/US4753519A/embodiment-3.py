"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 3. Optiland 0.7.1.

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
DISTANCE = 851.8174  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.607149, -2.33232e-07, 4.65257e-11, -2.27747e-14, 1.42096e-18),
    2: (0.0, -4.52352e-08, 4.64427e-11, -1.93136e-14, 1.65208e-18),
    5: (-6.91543, -6.08408e-06, 2.09362e-09, -5.55175e-13, 8.50045e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (94.526, 19.29, 1.494),  # 1
    (-565.96, 65.31, None),
    (161.846, 14.03, 1.662),
    (-190.719, 49.08, None),
    (-44.623, 3.51, 1.494),  # 5
    (INF, 4.74, 1.4),
    (INF, 9.91, 1.507),
    (-2060.953, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-3")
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
out["image"] = focus(lens)
print(json.dumps(out))
