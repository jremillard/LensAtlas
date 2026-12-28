"""US8638507B2/table-1: fisheye lens, 8 elements, 1.68 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.68 / 1.55

ASPHERES = {  # surface: conic constant, A4
    15: (0.0437, -0.0031),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.9444, 1.0, (1.743299, 49.22)),  # 1
    (4.75, 2.812, None),
    (289.0614, 0.8, (1.744001, 44.899)),
    (4.8652, 1.4782, None),
    (-18.2821, 0.8, (1.677902, 55.518)),  # 5
    (7.7897, 1.8876, None),
    (23.7713, 1.4, (1.805184, 25.046)),
    (-10.5745, 5.5064, None),
    (INF, 0.1, None),  # 9: stop
    (7.9602, 1.5, (1.487489, 70.44)),  # 10
    (-14.8669, 0.7928, None),
    (22.3286, 2.2, (1.620409, 60.34)),
    (-3.6, 0.7, (1.755199, 27.53)),
    (-189.1332, 0.7378, None),
    (12.3953, 1.8, (1.48463, 69.8)),  # 15
    (-5.1469, 0.1, None),
    (INF, 2.25, (1.516798, 64.198)),
    (INF, 3.1681, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8638507B2/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
