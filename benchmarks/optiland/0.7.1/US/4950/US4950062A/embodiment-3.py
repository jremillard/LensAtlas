"""Projection lens, 6 elements, 135.8 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.08789, -2.82412e-08, -1.91102e-11, -1.8659e-15, -1.72773e-19),
    2: (195.225, -6.67435e-08, -1.86886e-11, -5.52365e-17, -2.73816e-19),
    7: (3.5409, 7.19186e-08, 1.31845e-11, -5.89345e-15, 5.47376e-18),
    8: (-290.282, 3.81014e-07, 4.347e-11, -7.92356e-15, 8.44363e-18),
    9: (-0.0903765, -1.09203e-06, 3.53853e-10, -2.18574e-14, -9.53015e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (182.566, 13.0, 1.493834),  # 1
    (1150.616, 65.98, None),
    (119.259, 27.0, 1.518253),
    (-188.291, 0.63, None),
    (-263.246, 4.8, 1.624084),  # 5
    (349.81, 20.0, None),
    (127.71, 15.3, 1.493834),
    (-1148.49, 69.25, None),
    (-55.638, 5.0, 1.493834),
    (-60.0, 11.76, 1.4),  # 10
    (INF, 10.4, 1.54),
    (INF, -17.29071, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4950062A/embodiment-3")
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
