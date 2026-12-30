"""Camera lens, 6 elements, 4.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0051355246, -0.00035652299, -0.00053536977, -6.3698863e-05, 7.9993277e-05, 4.7861831e-05, -1.486177e-05, 3.6095246e-06),
    7: (-1.0, 0.0017092451, -0.0022160942, -0.00032318111, 0.00044896698, 8.4625108e-05, -5.2452017e-05, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.0050899737, 0.0038242317, -0.00020522243, -0.0001454431, 1.7126242e-06, 4.0645575e-05, 1.0787694e-06, -4.2884376e-06),
    10: (-1.0, -0.00061454567, 0.00077540717, -0.0002934056, -0.00034211634, -3.1663199e-05, 0.00013851698, 0.0, 0.0),
    11: (-1.0, -0.0070108481, 0.0016601079, -1.7823331e-05, -0.0016380659, -0.00052956386, 0.00048816991, 0.0, 0.0),
    12: (-1.0, -0.0041825659, -0.0036552371, -0.0025602851, -0.00059012182, 4.2203515e-05, 9.1618032e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.0233, 1.00005, 1.5891),  # 1
    (3.1453, 1.64365, None),
    (9.5311, 3.00019, 1.883),
    (-5.4755, 2e-05, None),
    (INF, 0.7, None),  # 5
    (-4.221, 0.7, 1.6336),
    (11.045, 0.15, None),
    (3.759, 2.3, 1.5339),
    (-5.1488, 0.2, None),
    (31.8403, 1.80007, 1.5339),  # 10
    (-11.8978, 0.50036, None),
    (-8.5603, 0.70002, 1.6336),
    (INF, 3.0, None),
    (INF, 1.1, 1.5168),
    (INF, 0.37981, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9383555B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
