"""Infrared lens, 3 elements, 1.192 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.16561, -0.17783, 2.2848, -58.17, 537.83, -2308.1, 3479.8),
    4: (90.001, -0.38297, 7.717, -134.81, 1072.7, -3862.2, 4950.5),
    5: (-0.50677, 2.8597, -5.9554, -66.323, 1167.1, -4762.4, 6367.8),
    6: (-1.5487, -0.43135, 5.6008, -58.963, 344.46, -743.88, 509.56),
    7: (-11.929, 2.0091, -21.131, 114.19, -396.02, 740.75, -629.21),
    8: (-6.9879, -0.52294, 1.5078, -11.792, 32.929, -57.999, 44.847),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.002, None),  # 1
    (INF, -0.002, None),
    (0.866, 0.398, 1.535),
    (-107.896, 0.215, None),
    (-0.412, 0.221, 1.6272),  # 5
    (-0.454, 0.03, None),
    (0.658, 0.256, 1.6272),
    (0.707, 0.379, None),
    (INF, 0.21, 1.517),
    (INF, 0.131, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10007096B2/embodiment-1")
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
