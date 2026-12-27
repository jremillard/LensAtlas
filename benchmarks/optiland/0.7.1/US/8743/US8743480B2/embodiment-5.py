"""US8743480B2/embodiment-5: wide-angle lens, 5 elements, 2.31 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.31 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.97, 0.633, (1.544, 55.9)),  # 1
    (-2.106, 0.301, None),
    (-5.135, 0.489, (1.544, 55.9)),
    (29.371, 0.013, None),
    (INF, 0.096, None),  # 5: stop
    (4.211, 1.149, (1.544, 55.9)),
    (-0.97, 0.418, None),
    (-0.485, 0.34, (1.64, 23.3)),
    (-1.354, 0.149, None),
    (0.774, 0.673, (1.535, 56.3)),  # 10
    (1.57, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-19.294, 2.1438e-02, -2.9635e-03, -7.6373e-05, 2.5028e-04, -4.888e-05, 3.7325e-06, 0.0),
    2: (-15.387, 3.5915e-02, -2.2578e-02, 1.4423e-02, -5.7353e-03, 1.3479e-03, -1.294e-04, 0.0),
    3: (-17.636, 8.5944e-02, -4.9245e-01, 1.3001e+00, -1.9528e+00, 1.547e+00, -4.909e-01, 0.0),
    4: (-1.0, -2.2305e-01, 4.1277e-01, -1.0684e+00, -3.3364e-02, 5.7664e+00, 1.0994e-09, 0.0),
    6: (-5.0421, -2.7007e-01, 2.4827e-01, -1.8226e+00, 4.2753e+00, -4.4923e+00, 2.6374e+00, 0.0),
    7: (-6.8061, -7.1823e-01, 9.9708e-01, -1.1837e+00, 6.5122e-01, -1.5998e-01, 1.3063e-02, 0.0),
    8: (-3.0504, -7.5406e-01, 1.9242e+00, -2.4653e+00, 1.7253e+00, -5.9844e-01, 6.9185e-02, 2.0868e-05),
    9: (-0.53839, -2.0101e-01, 7.4025e-01, -7.0063e-01, 3.7339e-01, -1.092e-01, 1.3533e-02, 0.0),
    10: (-5.5305, -2.6492e-03, -4.8199e-02, 3.4488e-02, -1.4523e-02, 3.4848e-03, -4.2671e-04, 1.3439e-05),
    11: (-0.69925, -7.9552e-02, -2.4962e-02, 2.638e-02, -1.097e-02, 2.403e-03, -2.7839e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743480B2/embodiment-5")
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
