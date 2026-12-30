"""Camera lens, 3 elements, 5.41 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.001796741, -1.628679e-06, -2.884838e-09, -1.783263e-11),
    2: (0.0, 0.000458525, 3.061548e-08, -2.75653e-09, -1.7826e-11),
    3: (0.0, -0.001139527, -1.040482e-06, -2.819457e-09, -1.782867e-11),
    4: (0.0, 0.00739666, 7.396606e-07, -2.722668e-09, -1.782451e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.1303, 1.0, 1.49018),  # 1
    (2.134, 0.52, None),
    (-2.2118, 1.0, 1.49018),
    (-2.2079, 0.2, None),
    (3.7211, 3.35, 1.7433),  # 5
    (5.9005, 2.455592, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940219A/example-1")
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
