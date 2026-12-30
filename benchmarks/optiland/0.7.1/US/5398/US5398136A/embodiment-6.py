"""Camera lens, 4 elements, 28 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (1.189, 0.00011941, 2.748e-05, -5.2443e-07, 4.5205e-10, 1.0787e-12),
    6: (9.098, 0.00063867, 4.0871e-05, -6.1606e-07, 4.3646e-09, -1.9069e-13),
    9: (-0.46487, 7.7745e-05, -6.8463e-06, 1.5725e-07, -2.0548e-09, 8.0756e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.233, 1.153, 1.64769),  # 1
    (37.825, 0.807, None),
    (8.352, 3.69, 1.7725),
    (-75.858, 0.923, None),
    (-13.184, 1.614, 1.84666),  # 5
    (-15.758, 1.269, None),
    (INF, 7.842, None),
    (-6.649, 1.845, 1.5834),
    (-10.319, 11.971828, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398136A/embodiment-6")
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
