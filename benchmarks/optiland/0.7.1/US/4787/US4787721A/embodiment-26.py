"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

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
    1: (0.0, -5.9864e-07, -1.6716e-10, -3.9211e-13, 7.9566e-17, -1.2142e-19),
    10: (0.0, -7.9943e-08, -6.7728e-11, -3.8689e-14, 2.6571e-17, -3.5059e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.0, 6.0, 1.4914),  # 1
    (60.0, 1.5, None),
    (55.583, 10.79, 1.7725),
    (181.473, 4.85, None),
    (-154.441, 5.0, 1.75),  # 5
    (136.225, 13.51, None),
    (83.302, 9.7, 1.6968),
    (-94.795, 35.17, None),
    (-29.72, 5.7, 1.4914),
    (-71.302, 28.2563, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-26")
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
