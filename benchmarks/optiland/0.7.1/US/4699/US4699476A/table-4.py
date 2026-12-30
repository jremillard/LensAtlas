"""Wide projection television lens with 4 lenses, 65.5 mm F/1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.525  # um
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 684.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 9.862e-07, 3.505e-10, 1.398e-14),
    5: (0.0, -4.952e-07, -1.777e-12, -6.372e-14),
    7: (-0.2256, 0.0, -6.854e-10, 1.054e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (151.8, 3.0, 1.5727),  # 1
    (146.6, 22.23, None),
    (89.3, 26.66, 1.5727),
    (-129.3, 4.23, None),
    (509.5, 29.29, 1.5727),  # 5
    (-86.6, 41.38, None),
    (-38.2, 5.0, 1.5727),
    (INF, 0.0, None),
    (INF, 6.0, 1.52),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699476A/table-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_picture"] = None  # this program cannot calculate it
print(json.dumps(out))
