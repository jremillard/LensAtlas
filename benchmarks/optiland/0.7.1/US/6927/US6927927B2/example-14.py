"""Miniature camera lens, 3 elements, 4.046 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.0781, 0.0089349, 0.0047221, -0.0010936, 0.00026309),
    2: (-15.0, 0.021091, 0.0065881, -0.0031253, 0.0014822),
    4: (1.1386, -0.036204, -0.025647, 0.063204, -0.070302),
    5: (-1.97822, 0.029364, -0.10042, 0.061685, -0.015831),
    6: (-3.0, -0.046735, 0.0063444, 0.0057281, -0.0026912),
    7: (-7.0, -0.06001, 0.024137, -0.0056437, 0.00043112),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.219, 1.013, 1.53048),  # 1
    (-64.896, 0.748, None),
    (INF, 0.5, None),
    (-4.392, 1.756, 1.53048),
    (-0.904, 0.1, None),  # 5
    (20.088, 0.725, 1.5834),
    (1.208, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 0.7262819, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-14")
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
