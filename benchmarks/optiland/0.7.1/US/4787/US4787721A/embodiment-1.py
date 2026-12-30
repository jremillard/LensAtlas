"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.3589e-06, 2.1943e-11, -1.2365e-13, -9.0639e-17, 8.4105e-20),
    9: (0.0, 1.1637e-06, 9.2487e-10, 1.893e-11, -5.163e-14, 7.3966e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.479, 11.44, 1.7725),  # 1
    (124.828, 4.43, None),
    (-159.644, 4.77, 1.76182),
    (103.019, 5.84, None),
    (233.488, 4.43, 1.4914),  # 5
    (322.928, 2.94, None),
    (80.815, 10.56, 1.62135),
    (-91.73, 29.68, None),
    (-25.829, 3.82, 1.4914),
    (-100.227, 0.5, None),  # 10
    (-201.268, 7.04, 1.77551),
    (-100.433, 25.63314, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-1")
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
