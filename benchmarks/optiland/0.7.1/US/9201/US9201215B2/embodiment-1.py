"""US9201215B2/embodiment-1: miniature camera lens, 5 elements, 2.89 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.89 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.202, None),  # 1: stop
    (1.069, 0.506, (1.544, 55.9)),
    (220.21, 0.007, None),
    (INF, 0.028, None),
    (-3.715, 0.24, (1.64, 23.3)),  # 5
    (-200.0, 0.306, None),
    (-7.794, 0.25, (1.64, 23.3)),
    (-11.52, 0.247, None),
    (-2.033, 0.275, (1.64, 23.3)),
    (-3.344, 0.043, None),  # 10
    (1.219, 0.627, (1.544, 55.9)),
    (1.033, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.287, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.014919, -7.3822e-02, 3.9046e-01, -2.1826e+00, 5e+00, -6.9235e+00, 2.175e+00, 0.0),
    3: (-90.0, -2.6352e-02, -2.4205e+00, 1.4491e+01, -4.4177e+01, 6.5572e+01, -3.8151e+01, 0.0),
    5: (-42.708, 6.8579e-02, -1.2405e+00, 1.0734e+01, -3.572e+01, 5.7823e+01, -3.4974e+01, 0.0),
    6: (-90.0, 2.2667e-01, 4.9252e-01, -1.102e+00, 5.2223e+00, -1.2257e+01, 1.4323e+01, 0.0),
    7: (-84.43, -3.8407e-01, 3.2548e-01, -1.0778e+01, 7.5169e+01, -2.4757e+02, 3.9993e+02, -2.5267e+02),
    8: (-90.0, 1.3567e-01, -2.5924e+00, 5.395e+00, -1.517e+00, -1.4478e+01, 2.6375e+01, -1.3783e+01),
    9: (-87.753, 1.0394e+00, -3.0254e+00, 3.5404e+00, -1.9564e+00, -5.6545e-01, 1.208e+00, -3.8406e-01),
    10: (-18.891, 8.7494e-01, -1.9634e+00, 2.0875e+00, -1.3821e+00, 5.7947e-01, -1.3629e-01, 1.2733e-02),
    11: (-11.798, -3.9148e-01, 6.2968e-02, 1.0965e-01, 4.0144e-03, -5.5931e-02, 2.4185e-02, -3.1923e-03),
    12: (-6.6702, -2.5366e-01, 1.9289e-01, -1.5327e-01, 8.6394e-02, -2.9723e-02, 5.3794e-03, -3.8056e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201215B2/embodiment-1")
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
