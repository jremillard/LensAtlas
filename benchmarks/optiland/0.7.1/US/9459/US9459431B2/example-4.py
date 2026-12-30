"""Wide-angle lens, 4 elements, 2.143 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-13.9419, -0.0024, -0.00099, 0.000266, -1.72e-05, 3.21e-07),
    2: (-0.83341, -0.11497, -0.0583, 0.083155, -0.03196, 0.0045),
    3: (2.898637, -0.08031, -0.09174, 0.343568, -0.3077, -5.43e-08),
    5: (-10.8189, -1.00824, 1.112719, -0.46846, 0.035767, -4.63e-09),
    6: (-8.5851, -0.16071, -0.03623, 0.085141, -0.02716, 0.00121),
    7: (-0.0394, -0.02758, -0.03682, 0.017381, -0.00307, 0.000151),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.7029, 0.8, 1.53048),  # 1
    (1.3, 0.8381, None),
    (3.0477, 0.8, 1.53048),
    (INF, 1.1191, 1.53048),
    (-10.0905, 0.2, None),  # 5
    (1.1157, 0.8, 1.632),
    (2.5697, 1.4996, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9459431B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
