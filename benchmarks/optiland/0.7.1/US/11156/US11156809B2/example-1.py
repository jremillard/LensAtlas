"""Lens for one eye of a stereo endoscope, 10 elements, 2.004 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d18, d20
    1: (27.0, 0.41, 1.66),
    2: (49.0, 0.92, 1.15),
    3: (109.0, 1.43, 0.64),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00344251, 0.000678741),
    6: (0.0, -0.000926457, 0.0),
    10: (0.0, -0.00239432, -4.61608e-05),
    18: (0.0, 0.00414838, 0.000289674),
    20: (0.0, 0.00273075, -0.000143734),
}  # fmt: skip


def rows(d18, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.54, 1.76823),  # 1
        (INF, 0.33, None),
        (INF, 0.54, 1.8061),
        (4.508, 0.76, None),
        (-3.795, 0.38, 1.7432),  # 5
        (5.082, 0.41, None),
        (13.931, 1.13, 1.883),
        (-3.163, 0.3, 1.56384),
        (-22.034, 0.47, None),
        (8.643, 0.87, 1.883),  # 10
        (-11.714, 0.55, None),
        (INF, 0.56, None),
        (19.694, 0.38, 1.84666),
        (3.021, 1.14, 1.883),
        (-6.629, 0.33, None),  # 15
        (-21.997, 0.33, 1.84666),
        (3.013, 1.09, 1.883),
        (-12.587, d18, None),
        (-7.252, 0.41, 1.8061),
        (-5.308, d20, None),  # 20
        (INF, 0.44, 1.51633),
        (INF, 0.02, 1.51),
        (INF, 0.44, 1.61061),
        (INF, 0.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["f_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
