"""US9417438B2/embodiment-4: wide-angle lens, 5 elements, 1.66 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.66 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.101, 0.36, (1.544, 55.9)),  # 1
    (5.986, 0.305, None),
    (INF, 0.047, None),  # 3: stop
    (27.942, 0.38, (1.544, 55.9)),
    (68.064, 0.033, None),  # 5
    (1.762, 0.23, (1.639, 23.5)),
    (2.001, 0.074, None),
    (-6.88, 0.78, (1.544, 55.9)),
    (-0.527, 0.03, None),
    (0.96, 0.27, (1.639, 23.5)),  # 10
    (0.432, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0699, 3.7069e-01, -3.9304e-01, 9.2317e-01, -1.2306e+00, 1.1439e+00, -4.3543e-01, 0.0),
    2: (-28.871, 8.1185e-01, -2.1252e+00, 8.0748e+00, -1.5135e+01, 1.1567e+01, -3.0412e+00, 0.0),
    4: (-90.0, -7.3995e-02, -2.5565e+00, 1.8767e+01, -9.4448e+01, 0.0, 0.0, 0.0),
    5: (-90.0, -2.7051e+00, 1.2448e+01, -6.4586e+01, 1.8093e+02, -2.2602e+02, 0.0, 0.0),
    6: (3.5862, -2.7872e+00, 9.2972e+00, -4.4462e+01, 1.2685e+02, -1.5898e+02, 7.0505e+01, 0.0),
    7: (-2.8802, -2.5318e-01, -1.6501e+00, 1.0308e+01, -3.1942e+01, 4.6718e+01, -2.4655e+01, 0.0),
    8: (23.684, 5.6889e-01, -1.8595e+00, 7.5351e+00, -2.1489e+01, 3.034e+01, -1.6092e+01, 0.0),
    9: (-2.0357, 3.0666e-01, -2.6827e+00, 7.696e+00, -1.2635e+01, 1.2589e+01, -5.1986e+00, 0.0),
    10: (-11.952, -1.7088e-02, -1.8572e+00, 4.8009e+00, -6.6202e+00, 4.9355e+00, -1.8013e+00, 2.4763e-01),
    11: (-3.8421, -4.3891e-01, 2.8964e-01, 2.2389e-02, -2.9739e-01, 2.7277e-01, -1.0724e-01, 1.6202e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417438B2/embodiment-4")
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
