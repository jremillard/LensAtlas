"""US10302916B2/embodiment-6: miniature camera lens, 4 elements, 3.34 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.34 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.178, None),  # 1: stop
    (2.67, 0.834, (1.526, 55.9)),
    (INF, 0.402, None),
    (5.321, 0.297, (1.637, 20.4)),
    (5.766, 0.728, None),  # 5
    (-0.797, 0.418, (1.619, 23.5)),
    (-1.012, 0.035, None),
    (1.504, 1.046, (1.619, 23.5)),
    (1.901, 1.0, None),
    (INF, 0.3, (1.51, 64.2)),  # 10
    (INF, 0.134, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.503, 5.207e-02, -2.9972e-02, -1.453e-02, 1.6956e-02, -7.619e-03, 0.0, 0.0),
    3: (0.0, -3.4639e-02, -5.6776e-02, 3.2374e-02, -1.1019e-02, 1.0874e-03, 0.0, 0.0),
    4: (-8.3773, 5.5213e-02, -3.1358e-01, 3.5994e-01, -3.015e-01, 1.3672e-01, -2.2852e-02, 0.0),
    5: (-77.683, 1.2318e-01, -2.1894e-01, 9.4718e-02, 5.7152e-02, -1.1036e-01, 5.6043e-02, -9.2765e-03),
    6: (-0.95384, 5.0771e-01, -7.1868e-01, 6.4641e-01, -3.1373e-01, 8.5488e-02, -1.0742e-02, 1.6268e-04),
    7: (-0.64748, 1.9571e-01, -3.4654e-01, 5.5198e-01, -5.5603e-01, 3.3585e-01, -1.0079e-01, 1.1587e-02),
    8: (-2.2368, -1.2904e-01, 8.1532e-02, -3.2349e-02, 6.2364e-03, -9.2127e-06, -1.9075e-04, 2.045e-05),
    9: (-0.68599, -1.3502e-01, 6.3085e-02, -2.6308e-02, 6.8733e-03, -1.0197e-03, 7.0649e-05, -1.3392e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302916B2/embodiment-6")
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
