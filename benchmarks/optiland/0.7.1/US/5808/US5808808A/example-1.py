"""US5808808A/example-1: wide-angle lens, 5 elements, 16.085 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 16.085 / 2.87

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 3.0558e-05, -6.9483e-08, 4.7957e-11, -1.9606e-15),
    2: (0.0, 5.1365e-05, 2.0701e-08, 2.7987e-10, -8.3838e-13),
    8: (0.0, 6.4243e-05, -1.3275e-06, 6.7514e-08, -1.4021e-09),
    10: (0.0, 5.6429e-05, 4.3681e-07, -1.2163e-09, 2.02e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.047, 3.873, (1.6968, 55.53)),  # 1
    (14.3899, 12.46, None),
    (108.0948, 3.538, (1.84666, 23.78)),
    (-653.5641, 16.87, None),
    (INF, 0.015, None),  # 5: stop
    (12.605, 1.0, (1.80518, 25.43)),
    (7.5285, 7.877, (1.6968, 55.53)),
    (-63.6768, 10.366, None),
    (-7.9374, 2.0, (1.6223, 53.2)),
    (-13.4209, 7.0151, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5808808A/example-1")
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
