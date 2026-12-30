"""Camera lens, 10 elements, 61.06 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    12: (-31.54014, -0.000188631, 0.0002861281, -7.19871e-05, 1.134194e-05, -2.726246e-07, -1.992572e-07, 2.806654e-08, -1.18193e-09),
    13: (60.1, -0.0001680437, 0.0001554805, -5.548409e-05, 1.067906e-05, -1.051099e-06, 4.143267e-08, 3.478004e-10, -4.029777e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (51.9744, 3.17, 1.48749),  # 1
    (INF, 0.1, None),
    (28.9998, 3.8, 1.58913),
    (52.7228, 0.1, None),
    (18.5122, 5.5, 1.72916),  # 5
    (57.135, 1.16, 1.6668),
    (12.7943, 4.2, None),
    (INF, 2.6, None),
    (-317.3207, 1.01, 1.51742),
    (17.18, 2.8, 1.497),  # 10
    (52.4398, 2.54, None),
    (34.5881, 2.6, 1.80348),
    (106.5522, 1.8, None),
    (INF, 1.8, 1.72916),
    (22.466, 3.55, None),  # 15
    (28.6691, 2.82, 1.51823),
    (77.4943, 1.81, None),
    (236.5466, 3.0, 1.804),
    (-56.9828, 18.46, None),
    (INF, 2.85, 1.5168),  # 20
    (INF, -0.001, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US20140247506A1/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
