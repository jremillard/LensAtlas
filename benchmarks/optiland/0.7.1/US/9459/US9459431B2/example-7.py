"""Wide-angle lens, 4 elements, 2.35 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-13.3828, -0.0047049, -0.00099189, 0.00037935, -2.9296e-05, 5.9658e-07),
    2: (-0.7959, -0.0098371, -0.0958, 0.071055, -0.022167, 0.0033587),
    3: (-5.8413, -0.11438, 0.10963, -0.060567, 0.0087072, 0.00019061),
    5: (-5.7076, -0.43935, 0.44651, -0.37485, 0.52554, -0.2775),
    6: (-30.0, -0.10454, -0.012268, 0.0935, -0.049946, 0.0070097),
    7: (-30.0, -0.012401, -0.0055713, 0.0040929, -0.00058743, -1.9745e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.361, 0.8, 1.53048),  # 1
    (1.532, 0.801, None),
    (2.807, 0.8, 1.632),
    (INF, 1.01, 1.53048),
    (-1.347, 0.2, None),  # 5
    (18.036, 0.8, 1.632),
    (7.0, 1.889, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459431B2/example-7")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
