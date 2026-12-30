"""Camera lens, 6 elements, 3.405 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 6
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    11: (0.21975, -0.00048682, 0.00011823, -3.4128e-05, 1.3024e-05, -2.7013e-06, 3.4363e-07, -2.5272e-08, 9.8701e-10, -1.5479e-11),
    12: (-31.49, -0.00043575, -1.7547e-05, 5.0023e-05, -1.4111e-05, 2.9721e-06, -4.2549e-07, 3.9803e-08, -2.1207e-09, 4.8905e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (41.791, 0.5, 1.6968),  # 1
    (3.957, 5.013, None),
    (-6.453, 4.0, 1.8348),
    (-9.778, 0.501, None),
    (9.3, 2.668, 1.6477),  # 5
    (-18.785, 2.22, None),
    (7.434, 1.511, 1.6204),
    (-6.519, 0.0, None),
    (-6.519, 0.5, 1.9525),
    (22.115, 1.875, None),  # 10
    (16.615, 1.131, 1.8017),
    (-16.615, 1.0, None),
    (INF, 0.4, 1.5233),
    (INF, 0.6, None),
    (INF, 0.4, 1.5168),  # 15
    (INF, 3.692, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12386151B2/embodiment-2")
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
