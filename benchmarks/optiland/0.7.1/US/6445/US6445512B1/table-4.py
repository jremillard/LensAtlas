"""Projection television lens with better contrast, 49.6 mm, F/1.05, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 993.533  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.8632e-06, 1.2763e-09, 3.438e-12, -6.1097e-15, 4.2936e-18, -1.1331e-21),
    2: (-6.1972, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.1839e-06, -4.2905e-09, -1.9417e-11, 2.8597e-14, -6.6246e-18, -3.4765e-21),
    5: (0.0, -1.2812e-05, 5.5247e-09, 2.6914e-12, -4.3688e-14, 8.9033e-17, -5.3343e-20),
    8: (0.0, -1.9297e-05, 1.2974e-08, -6.1575e-11, 3.9989e-14, 1.6017e-16, -1.6699e-19),
    9: (0.0, -1.807e-05, -2.077e-08, 1.2949e-11, 1.8452e-14, 6.6601e-17, -1.0037e-19),
    11: (0.0, 9.8735e-07, 5.2566e-09, 9.4191e-11, -3.0032e-13, 5.0136e-16, -5.025e-19),
    12: (0.0, 4.1978e-06, 2.7997e-08, -9.033e-11, 5.7192e-13, -1.3969e-15, 9.4989e-19),
    13: (0.0, -1.4926e-05, 8.6673e-08, -4.6562e-10, 1.5639e-12, -2.7407e-15, 2.0333e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2676.2499, 8.0, 1.49354),  # 1
    (-52.7129, 12.04758, None),
    (INF, 1.42639, None),
    (560.8589, 4.4, 1.59495),
    (34.1346, 0.88, None),  # 5
    (56.0863, 15.0, 1.64128),
    (-56.0863, 0.5, None),
    (32.7444, 8.0, 1.49354),
    (40.8753, 1.24197, None),
    (INF, 2.0, None),  # 10
    (-900.0738, 6.0, 1.49354),
    (-55.287, 16.97013, None),
    (-24.3908, 3.0, 1.49354),
    (-27.0, 10.0, 1.432),
    (INF, 2.0, 1.85513),  # 15
    (INF, -0.00011, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6445512B1/table-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
