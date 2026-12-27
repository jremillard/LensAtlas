"""US10185121B2/embodiment-6: miniature camera lens, 4 elements, 1.756 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1  # not given in the patent
EPD = 1.756 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.213383203, 0.287, (1.535, 56.27)),  # 1: stop
    (10.0, 0.217, None),
    (-2.85559673, 0.346, (1.535, 56.27)),
    (-0.998172253, 0.186, None),
    (-0.334118793, 0.2, (1.642, 22.46)),  # 5
    (-0.661019123, 0.037, None),
    (0.546198112, 0.585, (1.535, 56.27)),
    (0.917385213, 0.224, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.46, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-4.471116, -4.193161e-02, 1.009019e+01, -2.201461e+02, 2.580737e+03, -1.846305e+04, 8.178483e+04, -2.193929e+05, 3.256033e+05, -2.049493e+05),
    2: (111.6093, -2.81862e-01, -1.003995e+00, 3.28369e+00, -5.107254e+01, 3.305739e+02, -1.21652e+03, 2.628335e+03, -3.074451e+03, 1.476865e+03),
    3: (-12.04415, -1.264453e+00, 2.412395e+01, -5.43659e+02, 6.905988e+03, -5.48491e+04, 2.742621e+05, -8.374703e+05, 1.429002e+06, -1.045824e+06),
    4: (-26.09059, -1.819177e+00, -9.07936e+00, 2.134034e+02, -2.140849e+03, 1.248888e+04, -4.394552e+04, 9.248099e+04, -1.078529e+05, 5.370607e+04),
    5: (-1.581881, 5.287547e+00, -9.069676e+01, 8.401261e+02, -5.376898e+03, 2.494689e+04, -7.947889e+04, 1.611755e+05, -1.860124e+05, 9.272207e+04),
    6: (-2.863839, -9.649972e-01, -6.699782e-01, 1.222315e+01, -1.696104e+01, 5.932509e+01, -3.736859e+02, 9.333696e+02, -1.025428e+03, 4.278497e+02),
    7: (-7.415164, -4.093109e-01, 5.927374e-01, -2.679793e-01, -1.109103e+00, 2.514609e+00, -2.445115e+00, 1.263917e+00, -3.38695e-01, 3.732735e-02),
    8: (-1.609733, -6.820773e-01, 1.06111e+00, -1.308502e+00, 1.159339e+00, -7.139962e-01, 2.93494e-01, -7.587539e-02, 1.09589e-02, -6.636031e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185121B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
