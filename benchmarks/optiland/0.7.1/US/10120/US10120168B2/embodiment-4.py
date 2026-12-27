"""US10120168B2/embodiment-4: camera lens, 4 elements, 10.892 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.892 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.047, None),  # 1: stop
    (5.131202447, 1.5, (1.544, 55.96)),
    (43.03988364, 0.491, None),
    (10.26088975, 0.883, (1.66, 20.4)),
    (3.552563402, 0.744, None),  # 5
    (3.70614605, 1.398, (1.544, 55.96)),
    (27.9528839, 3.655, None),
    (192.508176, 1.54, (1.544, 55.96)),
    (6.186037833, 0.189, None),
    (INF, 0.5, (1.517, 64.13)),  # 10
    (INF, 1.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.538895, 7.730177e-03, -7.837261e-04, 8.597484e-05, -1.189916e-05, 1.214557e-06, -7.854607e-08, 2.065441e-09),
    3: (0.0, 1.44753e-02, -3.12966e-03, 4.057657e-04, -4.290652e-05, 3.004918e-06, -1.190481e-07, 2.044074e-09),
    4: (0.0, 1.361408e-02, -4.627437e-03, 8.267098e-04, -1.039245e-04, 8.44231e-06, -3.800183e-07, 7.256007e-09),
    5: (0.0, -3.416844e-03, -2.822138e-03, 6.512478e-04, -9.67941e-05, 9.190625e-06, -5.059643e-07, 1.150144e-08),
    6: (0.0, -5.078473e-03, -6.842036e-04, 2.742819e-04, -6.96458e-05, 9.561965e-06, -6.36494e-07, 1.542565e-08),
    7: (0.0, 1.327401e-03, -6.264659e-04, 2.824803e-04, -7.460511e-05, 1.082719e-05, -7.437857e-07, 1.853339e-08),
    8: (0.0, -1.215851e-02, -2.559966e-03, 1.105516e-03, -2.176317e-04, 1.683624e-05, 2.713177e-08, -4.459697e-08),
    9: (-6.678996, -1.025083e-02, -4.651985e-05, 1.735921e-04, -3.47071e-05, 3.049627e-06, -1.217347e-07, 1.733994e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10120168B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
