"""US8879168B1/embodiment-9: miniature camera lens, 4 elements, 1.08 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.08 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.005, None),  # 1: stop
    (3.007, 0.351, (1.544, 55.9)),
    (-0.607, 0.013, None),
    (-22.416, 0.15, (1.634, 23.8)),
    (1.695, 0.115, None),  # 5
    (-0.558, 0.4, (1.544, 55.9)),
    (-0.376, 0.05, None),
    (0.76, 0.238, (1.634, 23.8)),
    (0.402, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),  # 10
    (INF, 0.051, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.034, -1.5483e-01, -4.2982e+01, 6.8786e+02, -5.1269e+03, 0.0, 0.0, 0.0),
    3: (-22.871, -1.4788e+01, 1.6714e+02, -1.111e+03, 3.2094e+03, 0.0, 0.0, 0.0),
    4: (41.715, -5.8492e+00, -7.1804e+00, 4.2356e+02, -2.8529e+03, 7.2078e+03, 2.6674e-06, 0.0),
    5: (-3.6316, -6.7192e-01, -1.2857e+01, 6.2487e+01, -1.394e+02, 0.0, 0.0, 0.0),
    6: (-1.6921, 2.5307e-01, 5.7831e+01, -6.1701e+02, 3.1171e+03, -8.2016e+03, 1.0339e+04, -4.904e+03),
    7: (-1.658, -1.7784e+00, 1.881e+01, -1.2623e+02, 5.4323e+02, -9.8873e+02, 6.0142e+02, 0.0),
    8: (-18.86, 7.5597e-01, -1.4736e+01, 7.2513e+01, -1.9159e+02, 2.5617e+02, -1.6301e+02, 3.9268e+01),
    9: (-3.5662, -1.3913e+00, 2.5323e+00, -1.1998e+00, -5.1466e+00, 8.4214e+00, -4.2941e+00, 6.5551e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879168B1/embodiment-9")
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
