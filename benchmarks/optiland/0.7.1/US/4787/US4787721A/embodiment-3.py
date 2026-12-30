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
    5: (0.0, -8.7983e-07, 1.83e-10, 1.0957e-12, -6.6739e-16, 7.8273e-20),
    11: (0.0, 7.3632e-07, -5.901e-09, 3.0835e-11, -6.1675e-14, 6.6071e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (39.635, 13.58, 1.7425),  # 1
    (140.441, 3.93, None),
    (-179.613, 4.53, 1.75),
    (80.764, 6.45, None),
    (201.831, 4.43, 1.4914),  # 5
    (316.285, 3.05, None),
    (103.482, 8.07, 1.717),
    (-105.78, 16.64, None),
    (-32.981, 4.03, 1.4914),
    (-44.97, 6.54, None),  # 10
    (-25.868, 4.53, 1.4914),
    (-35.312, 32.51751, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-3")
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
