"""US12699252B2/embodiment-3: wide-angle lens, 5 elements, 1.28 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 450.0
STOP = 3
EPD = 1.28 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (112.2024, 0.329, (1.587, 28.3)),  # 1
    (2.09386, 0.468, None),
    (INF, 0.023, None),  # 3: stop
    (2.34716, 0.45, (1.544, 56)),
    (-1.28496, -0.128, None),  # 5
    (INF, 0.148, None),
    (-4.6923, 0.18, (1.614, 25.6)),
    (4.3248, 0.139, None),
    (1.78736, 0.72, (1.544, 56)),
    (-0.72657, -0.359, None),  # 10
    (INF, 0.675, None),
    (-3.2355, 0.245, (1.669, 19.5)),
    (0.93794, 0.15, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.205, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (0.0, 6.9738349e-01, -4.481168e-01, -2.4033699e+00, 1.4767657e+01, -3.6956329e+01, 4.9749638e+01, -3.4665932e+01, 9.6147509e+00, 0.0, 0.0, 0.0, 0.0),
    2: (-31.427, 1.0148161e+00, 1.9995143e+01, -3.2073572e+02, 2.808273e+03, -1.4260716e+04, 4.2036102e+04, -6.5508441e+04, 4.1046023e+04, 0.0, 0.0, 0.0, 0.0),
    4: (-12.0119, 2.4020895e-01, -1.2349718e+00, 2.3069871e+01, -3.1526077e+02, 1.9177741e+03, -5.9837796e+03, 6.3935329e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.82739, -5.5934421e-01, 4.446909e+00, -9.5146518e+00, -1.9255697e+01, -1.6408805e+03, 1.4802033e+04, -5.091427e+04, 7.9377987e+04, -4.6566715e+04, 0.0, 0.0, 0.0),
    7: (30.2788, -2.1420142e+00, 2.042075e+01, -1.8930668e+02, 1.5572223e+03, -1.0806543e+04, 4.8865865e+04, -1.3131865e+05, 1.9781426e+05, -1.3192218e+05, 0.0, 0.0, 0.0),
    8: (-43.4848, -1.5463655e+00, 1.1893374e+00, 7.772808e+01, -8.7094186e+02, 4.9591761e+03, -1.7075979e+04, 3.5728133e+04, -4.140306e+04, 2.0275273e+04, 0.0, 0.0, 0.0),
    9: (-31.6588, -6.1760213e-02, -2.8142479e-01, -1.5786213e+00, 2.8594559e+01, -1.5163767e+02, 4.1473002e+02, -6.4712533e+02, 5.5509397e+02, -2.0363163e+02, 0.0, 0.0, 0.0),
    10: (-2.06948, 4.9076796e-01, -3.5253229e+00, 1.5590219e+01, -4.8493291e+01, 9.7511118e+01, -1.1550606e+02, 6.5599162e+01, -4.9661565e+00, -6.6718299e+00, 0.0, 0.0, 0.0),
    12: (3.93788, -5.6616527e-01, 4.0296666e+00, -6.6529592e+01, 4.2254237e+02, -1.4925869e+03, 3.2546273e+03, -4.4888175e+03, 3.8199645e+03, -1.8309349e+03, 3.7787499e+02, 0.0, 0.0),
    13: (-5.92469, -1.4986947e-01, -2.2271592e+00, 9.0439073e+00, -1.8959186e+01, 2.6010194e+01, -2.5552578e+01, 1.8730426e+01, -1.0278038e+01, 4.080075e+00, -1.0915656e+00, 1.7403779e-01, -1.2455572e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12699252B2/embodiment-3")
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
