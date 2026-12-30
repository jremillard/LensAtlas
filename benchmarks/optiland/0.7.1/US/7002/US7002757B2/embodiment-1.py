"""Camera lens, 4 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.1431, 4.9672, -4.2644, 5.148, 135.12),
    4: (-1.7219, 2.6841, 4.7214, -152.57, 392.75),
    8: (-3.4069, 3.1824, -17.944, 10.571, -36.334),
    9: (-2.6567, 4.725, -26.54, 16.592, 26.011),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2672, 0.21474, 1.84666),  # 1
    (1.7472, 0.32888, None),
    (-0.4666, 0.27894, 1.4902),
    (-0.5653, 0.30941, None),
    (INF, 0.15086, None),  # 5
    (-2.0764, 0.67664, 1.62299),
    (-0.6013, 0.02863, None),
    (0.4987, 0.17179, 1.4902),
    (0.4485, 0.57947, None),
    (INF, 0.1861, 1.5168),  # 10
    (INF, 0.005842, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7002757B2/embodiment-1")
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
