"""Wide-angle lens for a small camera, 2 plastic lenses, 4.16 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000452036, 6.24393e-08, 4.351808e-10, 7.253029e-13),
    2: (0.0, 0.001681441, -1.423342e-06, 2.989874e-10, 7.053432e-13),
    3: (0.0, -0.001244134, -1.625571e-07, -5.269314e-10, -8.65265e-13),
    4: (0.0, 0.006704745, -3.230594e-07, -5.41379e-10, -8.746168e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (55.059, 4.2, 1.52832),  # 1
    (2.25, 3.2, None),
    (3.183, 3.3, 1.49217),
    (-3.855, 0.5, None),
    (INF, 1.8, 1.51825),  # 5
    (INF, 4.857976, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104553A/embodiment-2")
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
out["bf_air"] = None  # this program cannot calculate it
out["f1_over_f"] = None  # this program cannot calculate it
print(json.dumps(out))
