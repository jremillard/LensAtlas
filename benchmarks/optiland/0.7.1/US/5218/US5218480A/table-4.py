"""Wide-angle projection lens with a long back distance, 89.97 mm, F/4.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 2916.327  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, -1.1683e-06, -3.4876e-10, -6.8143e-14, -6.8563e-16, 6.2876e-19, -3.3575e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (232.5495, 15.0, 1.48951),  # 1
    (-2439.08, 0.0, None),
    (146.7255, 5.5, 1.71615),
    (61.2762, 80.1134, None),
    (118.8177, 3.0, 1.71615),  # 5
    (28.3211, 15.0, 1.72733),
    (56.1212, 45.12, None),
    (INF, 14.9999, None),
    (-449.4696, 12.0, 1.51872),
    (-37.7949, 3.0, 1.81264),  # 10
    (-80.3022, 13.3733, None),
    (-64.1311, 10.0, 1.49354),
    (-71.9387, 1.0, None),
    (-250.9194, 12.0, 1.51872),
    (-51.3697, 231.5135, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218480A/table-4")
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
