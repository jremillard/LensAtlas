"""Camera lens, 3 elements, 26 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.54641, -5.59191e-05, 2.82869e-06, -2.95206e-07, 2.76936e-09),
    5: (-0.73833, 0.00101408, -8.43128e-06, -7.39282e-08, -1.84385e-10),
    6: (-0.3841, 0.00167494, -2.14893e-05, 2.09229e-07, -7.42296e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.504, 3.65, 1.492),  # 1
    (6.679, 1.33, None),
    (INF, 0.42, None),
    (33.398, 7.56, 1.492),
    (-5.339, 2.04, None),  # 5
    (-7.062, 2.0, 1.492),
    (39.001, 13.4509, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-21")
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
