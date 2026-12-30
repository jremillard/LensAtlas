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
    1: (-0.469505, -0.00016295, -3.3173e-06, -3.3109e-08, -6.7807e-10),
    4: (-4.575959, 2.2192e-05, 1.936e-06, -3.6932e-08, 3.5578e-10),
    6: (-0.336228, -0.00017623, -2.5179e-06, 1.072e-07, -3.211e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.721, 1.6, 1.492),  # 1
    (14.434, 1.62, None),
    (INF, 3.09, None),
    (29.024, 3.95, 1.492),
    (-9.123, 4.14, None),  # 5
    (-6.561, 1.6, 1.492),
    (-50.976, 12.37628, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-24")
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
