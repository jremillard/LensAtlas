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
    3: (-2.218, 0.41917, 3.2949, -52.974, 204.28),
    4: (-2.0069, 1.3561, -4.9426, -30.184, 459.01),
    8: (-0.5026, -0.033312, -11.781, 38.501, -105.37),
    9: (-1.7306, 1.7265, -17.674, 40.15, -52.184),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-30.3133, 0.3164, 1.84666),  # 1
    (-3.3382, 0.3113, None),
    (-0.5367, 0.3718, 1.4902),
    (-0.6195, 0.3123, None),
    (INF, 0.1898, None),  # 5
    (-1.137, 0.6327, 1.72916),
    (-0.659, 0.0396, None),
    (0.5626, 0.2215, 1.4902),
    (0.505, 0.68, None),
    (INF, 0.2, 1.5168),  # 10
    (INF, 0.006156, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900948B2/embodiment-3")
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
