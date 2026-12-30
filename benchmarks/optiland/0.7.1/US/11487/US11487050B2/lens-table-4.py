"""Camera lens, 4 elements, 45.59 mm, f/13.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -4.61041e-06, 1.21044e-08, -3.5296e-12),
    4: (0.0, 2.17893e-06, -2.20791e-10, 0.0),
    6: (0.0, -1.56415e-06, 1.72159e-09, -2.99784e-12),
    9: (0.0, 6.74838e-07, -9.11601e-10, 6.34371e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (4627.206, 11.83, 1.5311),
    (-45.008, 1.0, None),
    (-102.526, 2.5, 1.64),
    (-500.0, 1.2, None),  # 5
    (122.504, 9.67, 1.5311),
    (-129.021, 1.0, None),
    (239.832, 17.55, 1.5311),
    (-72.37, 31.51, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11487050B2/lens-table-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
