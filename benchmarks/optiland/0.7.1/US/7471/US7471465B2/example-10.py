"""Small fisheye lens, 5 elements, 0.48 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-13.1716, 0.00592, -9.047e-06, -2.882e-06, 3.165e-09),
    4: (-2.0764, 0.01029, 0.001173, 0.0001466, -9.197e-07),
    6: (-0.5703, -0.003261, -0.002997, -0.0003647, 0.000123),
    9: (-0.8584, -0.09631, 0.5708, -1.542, 0.0),
    10: (-1.8216, 0.1697, 0.04693, 0.4896, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.734, 0.8, 1.5251),  # 1
    (7.308, 2.638, None),
    (81.463, 0.6, 1.5251),
    (1.434, 1.537, None),
    (-17.839, 0.7, 1.5251),  # 5
    (1.414, 0.409, None),
    (2.162, 4.05, 1.8467),
    (4.902, 0.1, None),
    (0.973, 1.57, 1.5251),
    (-0.985, 0.558, None),  # 10
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-10")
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
