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
    1: (-0.48513, -9.10794e-05, 4.65296e-06, -4.21207e-07, 4.62382e-09),
    5: (-0.36938, 0.000596004, 4.04318e-06, -5.24697e-08, 8.11129e-10),
    6: (-0.28668, 0.000731662, -2.29029e-07, -3.9676e-08, 5.287e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.734, 1.99, 1.492),  # 1
    (9.055, 2.02, None),
    (INF, 3.06, None),
    (51.857, 4.14, 1.492),
    (-6.84, 2.81, None),  # 5
    (-8.153, 2.0, 1.492),
    (43.221, 13.09886, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-18")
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
