"""US9904034B2/embodiment-2: wide-angle lens, 4 elements, 1.91 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 1.91 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.147, 0.288, (1.544, 56)),  # 1
    (2.65, 0.1, None),
    (INF, 0.111, None),  # 3: stop
    (-1.986, 0.2, (1.66, 20.4)),
    (-2.242, 0.261, None),  # 5
    (-3.226, 0.526, (1.544, 56)),
    (-0.722, 0.1, None),
    (1.532, 0.243, (1.607, 26.6)),
    (0.759, 0.369, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.073181, 8.4949e-02, 5.46e-01, -5.4919e-01, 1.5337e+00, 3.7983e+00, 0.0, 0.0),
    2: (-16.175, 3.1858e-01, -2.5493e-01, 5.1973e+00, -1.9824e+01, 2.0017e+01, 1.0175e+01, 0.0),
    4: (0.73545, -1.796e-01, -3.7075e-01, -1.8684e+00, 1.629e-01, -1.5044e+01, 0.0, 0.0),
    5: (3.7527, 2.7845e-04, 3.0845e-02, -1.0466e+00, 4.5747e-01, -6.8798e+00, 0.0, 0.0),
    6: (4.8684, 3.2333e-02, -6.6362e-02, 3.3135e-01, -9.2498e-02, -2.9933e-01, 1.5854e-01, -3.2318e-01),
    7: (-1.3457, 1.6983e-01, -4.4846e-01, 3.044e-01, -2.1863e-02, 4.6412e-01, 2.5195e-02, 0.0),
    8: (-26.658, -3.5143e-02, -1.6945e-01, 2.0821e-01, -1.4489e-01, 6.0505e-02, -1.1819e-02, 6.2592e-04),
    9: (-6.3949, -9.1797e-02, 3.6336e-02, -3.3242e-02, 2.4893e-02, -1.1868e-02, 2.8423e-03, -2.5541e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9904034B2/embodiment-2")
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
