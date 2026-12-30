"""Camera lens, 6 elements, 3.366 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 6
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    11: (-21.765, 0.00041269, -0.00064982, 0.00038697, -0.00016369, 4.4967e-05, -8.0175e-06, 9.0025e-07, -5.7812e-08, 1.6125e-09),
    12: (-13.188, 0.00095827, -0.0013082, 0.00086609, -0.00034481, 8.7325e-05, -1.4157e-05, 1.4261e-06, -8.1277e-08, 1.9995e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.278, 1.2, 1.6968),  # 1
    (3.212, 4.052, None),
    (-5.165, 2.462, 1.8348),
    (-7.509, 0.09, None),
    (6.644, 2.188, 1.6477),  # 5
    (-23.524, 1.031, None),
    (6.525, 1.912, 1.6204),
    (-6.525, 0.0, None),
    (-6.525, 0.6, 1.9525),
    (12.58, 0.42, None),  # 10
    (13.092, 1.295, 1.8017),
    (-11.236, 1.0, None),
    (INF, 0.4, 1.5233),
    (INF, 0.6, None),
    (INF, 0.4, 1.5168),  # 15
    (INF, 3.352, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12386151B2/embodiment-1")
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
