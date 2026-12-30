"""Very wide projection lens with a prism inside, 6.8 mm, F/3, field 120 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.118836, -4.6878e-06, 6.57e-10, -1.7687e-11, 2.1981e-14),
    24: (-1.6613, -9.2184e-07, -1.5153e-08, 3.6094e-12, -6.4012e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (531.34, 11.0, 1.60311),  # 1
    (2838.87, 0.1, None),
    (149.577, 4.5, 1.7725),
    (28.59, 17.9, None),
    (29.671, 2.3, 1.7725),  # 5
    (22.91, 0.5, 1.5486),
    (14.36, 25.0, None),
    (INF, 45.0, 1.62004),
    (INF, 5.574, None),
    (70.03, 1.0, 1.804),  # 10
    (12.13, 0.1, None),
    (12.64, 3.5, 1.76182),
    (-235.77, 1.627, None),
    (INF, 10.736, None),
    (117.04, 5.0, 1.497),  # 15
    (-16.625, 0.1, None),
    (-21.01, 4.35, 1.72047),
    (17.89, 7.5, 1.497),
    (-52.23, 0.1, None),
    (154.69, 7.85, 1.497),  # 20
    (-19.785, 1.7, 1.72047),
    (-36.25, 0.1, None),
    (389.78, 8.5, 1.48749),
    (-21.14, 6.6, None),
    (INF, 37.0, 1.51633),  # 25
    (INF, -0.09220977, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6947222B2/embodiment-4")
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
