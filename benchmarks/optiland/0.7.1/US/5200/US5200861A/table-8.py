"""Wide-angle projection lens with even light, 35 mm, F/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1085.063  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.2425e-05, 2.6497e-07, -7.3671e-09, 1.0326e-10, -6.0311e-13, 1.3583e-15),
    2: (0.0, 7.4007e-05, 1.173e-06, -5.0579e-10, -3.2124e-11, -3.639e-13, 1.4851e-14),
    4: (0.0, -6.1098e-05, 4.4763e-07, -1.3943e-08, 1.3806e-11, 1.6313e-12, -2.128e-14),
    5: (0.0, -3.2058e-05, -2.8361e-07, 6.9455e-09, -1.0114e-10, 6.2754e-13, -1.588e-15),
    11: (0.0, -4.96e-06, -3.358e-10, -3.8429e-12, 9.2244e-15, -3.6573e-18, -5.9097e-21),
    12: (0.0, 6.1384e-06, -7.0862e-09, 2.5922e-12, 2.8554e-15, 3.7778e-18, -9.4612e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.5354, 7.0, 1.49354),  # 1
    (16.2348, 6.77, None),
    (INF, 4.2009, None),
    (-13.243, 7.0, 1.49354),
    (-20.735, 0.5, None),  # 5
    (-264.5262, 7.0, 1.79014),
    (-28.3891, 5.153, None),
    (-2892.494, 18.0, 1.59142),
    (-21.8366, 2.0, 1.81264),
    (-150.073, 11.8696, None),  # 10
    (40.1802, 16.0, 1.49354),
    (-60.3706, 29.4427, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-8")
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
