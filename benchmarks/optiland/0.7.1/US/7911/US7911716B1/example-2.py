"""Projection lens, 6 elements, 14.051 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (-19.3573, 0.0015405, -1.31e-05, 4.6944e-06, -4.3711e-07, -3.5285e-09, 2.5518e-09, -1.0934e-10),
    6: (-69.443, 0.0022331, -0.00011417, -8.3352e-08, 7.0387e-07, -4.9956e-08, 9.862e-10, -1.5635e-11),
    8: (-4.77467, 0.0036161, -5.764e-06, -2.8501e-05, 4.6477e-06, -3.3397e-07, 1.5224e-08, -4.8052e-10),
    9: (-96.2801, 0.0037748, -0.00060345, 0.00013846, -2.2658e-05, 2.5427e-06, -1.5636e-07, 3.6694e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.56726, 0.774597, 1.69592),  # 1
    (-49.3447, 1.068661, None),
    (-8.85348, 1.277076, 1.804581),
    (-6.7022, 0.05, None),
    (10.89912, 1.5055, 1.806073),  # 5
    (-25.2964, 0.0, None),
    (INF, 0.01962, None),
    (7.321552, 1.415775, 1.7746),
    (12.7861, 0.739861, None),
    (76.02054, 0.782778, 1.84241),  # 10
    (5.662418, 9.795562, None),
    (10.6557, 2.982835, 1.67511),
    (60.51079, 1.325, None),
    (INF, 0.65, 1.508469),
    (INF, 0.709, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7911716B1/example-2")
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
