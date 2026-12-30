"""Wide-angle lens, 3 elements, 0.273 mm, f/3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.014  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.32836, -15.5438, -14.1717, -163.171, 617.353, 11025.6),
    3: (0.0, 16.4151, 14.6452, -338.912, -5858.73, -186339.0, -4656760.0),
    4: (-17.5374, 14.1791, -67.4238, -130.252, -182.588, 48922.8, 1251340.0),
    5: (-12.8678, -9.41961, 72.0759, 165.486, -28438.3, -579999.0, 100497000.0),
    7: (2.3672, -12.6715, 617.218, 252732.0, 17337700.0, 82703400.0, -215756000000.0),
    8: (-0.9986, 1.52868, -72.1124, 7039.14, 245533.0, 7791510.0, 292319000.0),
    9: (6.6857, 5.81604, -23.4589, -111.135, -1299.76, -15822.2, -268141.0),
    10: (20.0, -3.97802, -20.6706, -25.3867, 287.569, -1949.59, -183457.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (INF, 0.141, 1.5311),
    (INF, 0.043, None),
    (-0.37496, 0.177, 1.6349),
    (-0.30569, 0.085, None),  # 5
    (INF, 0.071, None),
    (-0.48652, 0.181, 1.5311),
    (-0.16989, 0.1, None),
    (0.83415, 0.162, 1.5311),
    (-3.99663, 0.12511, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12174343B2/example-11")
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
