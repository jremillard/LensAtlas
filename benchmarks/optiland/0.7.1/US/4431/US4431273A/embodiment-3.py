"""Wide-angle lens, 14 elements, 14.35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.1426e-05, 3.996e-09, -1.2456e-11, 9.6532e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (63.34, 10.0, 1.6031),  # 1
    (83.78, 0.15, None),
    (42.29, 3.1, 1.6975),
    (20.9, 9.7, None),
    (38.34, 1.7, 1.6968),  # 5
    (19.32, 6.5, None),
    (33.72, 1.3, 1.6935),
    (17.18, 5.98, None),
    (INF, 1.8, 1.5163),
    (INF, 0.8, None),  # 10
    (75.66, 1.5, 1.6968),
    (13.08, 7.4, 1.6034),
    (-85.24, 0.15, None),
    (35.39, 0.9, 1.7725),
    (11.18, 1.14, None),  # 15
    (13.62, 6.0, 1.5762),
    (869.4, 2.5, None),
    (1670.09, 5.4, 1.5112),
    (-31.15, 0.2, None),
    (116.28, 5.4, 1.699),  # 20
    (-18.13, 2.15, 1.5955),
    (55.04, 1.15, None),
    (-89.41, 0.8, 1.9229),
    (28.23, 5.1, 1.4875),
    (-16.7, 0.15, None),  # 25
    (563.73, 2.75, 1.7725),
    (-39.93, 36.932081, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4431273A/embodiment-3")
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
