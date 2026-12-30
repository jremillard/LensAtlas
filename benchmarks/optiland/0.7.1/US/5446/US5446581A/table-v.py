"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 120 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.256502, 0.0, 0.0, 0.0, 0.0),
    3: (3.477239, -8.47012e-06, -1.01446e-08, 2.68179e-12, -1.5874e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.69562, 2.5, 4.018351),  # 1
    (16.06076, 35.0, None),
    (-292.29014, 3.0, 4.018351),
    (-89.53092, 10.0, None),
    (238.76154, 4.0, 3.423273),  # 5
    (-62.6108, 2.0, None),
    (INF, 2.5, 3.423273),
    (INF, 1.0, None),
    (INF, 15.162707, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446581A/table-v")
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
