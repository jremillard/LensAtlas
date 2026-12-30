"""Wide-angle lens, 8 elements, 3.8 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.0001319, 8.297e-08, -6.5098e-12, -1.0199e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.744, 2.0, 1.7725),  # 1
    (8.885, 4.4, None),
    (34.062, 1.8, 1.83481),
    (9.698, 3.13, None),
    (-25.885, 1.44, 1.8044),  # 5
    (11.491, 6.66, 1.84666),
    (-24.688, 16.14, None),
    (-1896.202, 5.06, 1.6691),
    (-15.207, 0.1, None),
    (159.406, 1.5, 1.84666),  # 10
    (12.35, 8.02, 1.6968),
    (-35.361, 2.85, None),
    (48.044, 4.96, 1.7725),
    (-24.043, 5.94, None),
    (INF, 6.0, 1.49782),  # 15
    (INF, 0.001553, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477389A/embodiment-4")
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
