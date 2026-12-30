"""Camera lens, 6 elements, 4.881 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0118, 0.000402, -3.52e-05, 9.29e-07, -1.15e-07, 1.82e-09),
    4: (-0.9914, 0.00216, -3.47e-05, -4.6e-06, -4.56e-07, 2.69e-08),
    5: (6.4835, -4.07e-05, 6.76e-05, -9.86e-06, 7.38e-07, -2.29e-08),
    6: (-8.8025, 0.000135, -2.68e-05, 1.77e-05, -1.86e-06, 7.75e-08),
    11: (0.4949, 0.00133, -6.9e-05, 1.36e-05, -1.17e-06, 3.1e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.0643, 1.5, 1.8),  # 1
    (4.9924, 2.2908, None),
    (6.5, 2.1808, 1.81),
    (3.7016, 5.9783, None),
    (11.434, 3.2988, 1.74),  # 5
    (-11.434, 0.1214, None),
    (INF, 0.2641, None),
    (8.5, 5.0, 1.5),
    (-8.5, 0.8, 1.81),
    (8.8181, 1.9125, 1.52),  # 10
    (-11.5649, 1.0035, None),
    (INF, 0.55, 1.62),
    (INF, 1.5131, None),
    (INF, 0.4, 1.52),
    (INF, 3.5594, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12061317B2/table-4")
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
