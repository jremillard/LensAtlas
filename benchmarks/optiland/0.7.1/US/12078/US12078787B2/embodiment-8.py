"""US12078787B2/embodiment-8: telephoto lens, 5 elements, 22.76 mm, f/3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 22.76 / 3.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.29, 1.75, (1.545, 56.1)),  # 1
    (61.178, 0.05, None),
    (16.748, 1.351, (1.544, 56)),
    (58.554, 0.13, None),
    (INF, -0.064, None),  # 5: stop
    (17.042, 1.087, (1.639, 23.5)),
    (5.62, 0.71, None),
    (INF, 1.087, None),
    (-3.342, 1.213, (1.544, 56)),
    (-3.581, 0.127, None),  # 10
    (14.183, 1.1, (1.66, 20.4)),
    (16.912, 13.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.514, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.38967, 1.0128e-04, 3.0904e-05, -9.9111e-06, 1.0662e-06, -5.9582e-08, 1.6836e-09),
    2: (0.0, -6.4581e-04, 2.8794e-04, -4.4137e-05, 2.7463e-06, -6.3447e-08, 7.7039e-10),
    3: (0.0, -1.0008e-03, 1.1705e-04, 3.1314e-05, -7.3732e-06, 5.3894e-07, -1.3878e-08),
    4: (0.0, -3.9912e-03, 1.7678e-03, -3.4422e-04, 3.595e-05, -1.9462e-06, 4.1653e-08),
    6: (0.0, -5.063e-03, 2.3997e-03, -5.5264e-04, 6.5092e-05, -3.784e-06, 8.6597e-08),
    7: (0.0, -3.7069e-03, 1.348e-03, -3.3353e-04, 4.3475e-05, -2.701e-06, 6.3462e-08),
    9: (0.0, 2.2329e-03, 1.2619e-03, -1.6482e-04, 1.8702e-05, -1.3549e-06, 6.1907e-08),
    10: (-1.8754, -2.7778e-03, 6.0994e-04, -3.826e-05, -3.4376e-07, 1.1874e-07, -2.3659e-09),
    11: (0.0, -4.0856e-03, 4.4433e-05, 5.9328e-05, -9.6862e-06, 6.0453e-07, -1.353e-08),
    12: (0.0, -4.2848e-03, -1.8802e-06, 6.0294e-05, -8.6675e-06, 5.1185e-07, -1.1243e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078787B2/embodiment-8")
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
