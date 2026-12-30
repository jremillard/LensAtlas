"""Camera lens, 6 elements, 10 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.37863, -0.00016581, 1.6435e-05, -1.8394e-06, 6.1707e-08),
    11: (-303.79, 0.00020133, 4.7595e-07, -2.1844e-08, 3.0723e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.537, 1.26, 1.58313),  # 1
    (4.856, 0.7, None),
    (7.452, 2.32, 1.883),
    (77.48, 2.25, None),
    (INF, 2.21, None),  # 5
    (INF, 0.88, None),
    (-5.057, 0.7, 1.92286),
    (-20.075, 2.96, 1.883),
    (-6.202, 0.13, None),
    (12.133, 2.62, 1.6935),  # 10
    (-88.411, 2.53, None),
    (INF, 2.79, 1.51633),
    (INF, 5.855573, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6865031B2/embodiment-1")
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
