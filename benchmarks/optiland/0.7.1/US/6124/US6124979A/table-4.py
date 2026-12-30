"""Wide projection lens for a liquid crystal television, 21.9 mm, F/1.37, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.545  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (11.233818, 8.9794621e-06, -4.5678057e-09, 2.6952971e-12, -9.9702025e-16),
    2: (2.5130796, 8.9388432e-06, -4.3735433e-09, -2.885713e-13, 4.5959182e-16),
    18: (-165.54256, -1.6010483e-05, 1.2817797e-08, 4.2772799e-12, -7.971732e-15),
    19: (0.04138567, 7.2115198e-06, 1.1069138e-08, -4.5322348e-12, 1.7162394e-16),
    20: (-11.938299, 3.2883123e-05, -4.8532463e-08, 4.6334145e-11, -2.9198554e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (135.86, 10.416, None),
    (64.812, 3.0, 1.51877),
    (21.182, 16.0, None),
    (34.184, 3.0, 1.51877),  # 5
    (22.0, 10.385, None),
    (-63.791, 2.7, 1.51877),
    (500.0, 1.941, None),
    (43.0, 5.7, 1.8553),
    (-750.0, 1.4043, None),  # 10
    (2500.0, 4.9, 1.83945),
    (-48.378, 8.9292, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-38.718, 2.855, None),  # 15
    (49.773, 17.5, 1.62293),
    (-100.0, 8.7491, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 10.14, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (INF, 12.85, 1.44712),
    (INF, 0.8, 1.46624),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124979A/table-4")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
