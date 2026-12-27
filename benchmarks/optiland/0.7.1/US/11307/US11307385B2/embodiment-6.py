"""US11307385B2/embodiment-6: wide-angle lens, 4 elements, 0.83 mm, f/2.04. Optiland 0.7.1.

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
EPD = 0.83 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.33, 0.401, (1.545, 56.1)),  # 1
    (8.779, 0.809, None),
    (INF, 0.023, None),  # 3: stop
    (1.747, 0.525, (1.534, 55.9)),
    (0.772, 0.031, None),  # 5
    (0.441, 0.552, (1.544, 56)),
    (-0.413, -0.242, None),
    (INF, 0.272, None),
    (-1.328, 0.28, (1.66, 20.4)),
    (0.804, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.163, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-25.505, 6.2927e-01, -8.4846e-01, 9.6605e-01, -7.4336e-01, 3.842e-01, -1.2401e-01, 1.7331e-02),
    2: (0.0, 2.2752e+00, -7.6931e+00, 5.4618e+01, -2.77e+02, 8.4358e+02, -1.2921e+03, 7.4945e+02),
    4: (-61.127, 1.4225e+00, -4.0685e+01, 5.4105e+02, -4.1823e+03, 1.1595e+04, 0.0, 0.0),
    5: (-11.001, -6.8097e+00, 4.2195e+01, -3.7487e+02, 2.0156e+03, -5.5003e+03, 5.9079e+03, 0.0),
    6: (-4.7664, -1.9911e+00, 1.6678e+01, -1.7581e+02, 5.9838e+02, -6.2276e+02, 0.0, 0.0),
    7: (-7.6787, -7.6076e-01, 1.6589e+01, -2.4839e+02, 1.3187e+03, -3.1011e+03, 2.7782e+03, 0.0),
    9: (-0.3549, 2.6451e+00, -4.6222e+01, 1.7522e+02, 9.7687e+01, -1.9656e+03, 4.1118e+03, -2.6282e+03),
    10: (-15.14, -1.0077e+00, -1.4903e+00, 2.7141e+01, -8.7941e+01, 1.3151e+02, -9.6328e+01, 2.7925e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11307385B2/embodiment-6")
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
