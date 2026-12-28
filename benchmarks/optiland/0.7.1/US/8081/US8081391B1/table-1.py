"""US8081391B1/table-1: projection lens, 8 elements, 19.28 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 19.28 / 2

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-1762.0037, 0.0, 1.3719124e-05, 2.4610669e-05, -4.1057965e-06, 3.0940196e-07, -1.0868151e-08, 1.0507902e-10, 2.1134006e-12),
    2: (-10512.48, 0.0, 0.00016303474, -1.3420518e-05, 1.0043368e-06, -1.0977478e-07, 1.1220476e-08, -6.0191177e-10, 1.2789507e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (-505.465, 3.3, (1.491, 57.6)),  # 1
    (228.339, 6.0, None),
    (-360.055, 1.5, (1.48749, 70.5)),
    (17.19, 26.25, None),
    (41.315, 2.69, (1.7725, 49.6)),  # 5
    (-159.515, 11.4, None),
    (INF, 14.98, None),  # 7: stop
    (6819.474, 2.87, (1.713, 53.9)),
    (-35.618, 2.09, None),
    (-24.429, 1.0, (1.76182, 26.6)),  # 10
    (50.961, 1.74, None),
    (-80.651, 4.06, (1.713, 53.9)),
    (-38.386, 0.2, None),
    (53.722, 5.1, (1.60311, 60.6)),
    (-51.07, 1.4, None),  # 15
    (40.284, 5.98, (1.60311, 60.6)),
    (INF, 9.4, None),
    (INF, 26.0, (1.51633, 64.1)),
    (INF, 0.0131, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8081391B1/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
