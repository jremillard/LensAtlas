"""US10310229B2/embodiment-4: miniature camera lens, 6 elements, 3.97 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.97 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.371, 0.25, (1.66, 20.3)),  # 1
    (1.935, 0.52, None),
    (INF, -0.303, None),  # 3: stop
    (1.354, 0.571, (1.544, 55.9)),
    (55.126, 0.05, None),  # 5
    (27.669, 0.25, (1.66, 20.3)),
    (7.749, 0.587, None),
    (6.995, 0.256, (1.66, 20.3)),
    (5.655, 0.363, None),
    (20.562, 0.396, (1.66, 20.3)),  # 10
    (-170.935, 0.298, None),
    (-23.143, 0.698, (1.534, 55.9)),
    (2.374, 0.28, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.229, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.4632, -8.2039e-02, -8.3261e-03, -5.1068e-03, 3.0818e-02, -1.959e-02, 3.7912e-03, 0.0),
    2: (-6.2829, -7.6584e-02, -5.0433e-02, 5.5294e-02, 1.224e-02, -3.2982e-02, 1.2602e-02, -1.2426e-03),
    4: (-0.82814, 1.1492e-02, -2.3768e-02, 2.0645e-01, -5.2246e-01, 6.4882e-01, -3.4706e-01, 0.0),
    5: (-89.985, -8.4325e-02, 2.0556e-01, -4.4772e-01, 6.3741e-01, -5.3268e-01, 1.4157e-01, 0.0),
    6: (-1.1984, -1.4215e-01, 3.0739e-01, -5.0585e-01, 8.318e-01, -7.6074e-01, 2.9886e-01, 0.0),
    7: (-56.987, -3.2123e-02, 1.7934e-01, -2.7386e-01, 6.4848e-01, -7.5969e-01, 4.2527e-01, 0.0),
    8: (-76.687, -1.7719e-01, 2.6932e-01, -1.0744e+00, 2.3024e+00, -3.0798e+00, 2.1723e+00, -6.4332e-01),
    9: (15.138, -2.243e-01, 2.6102e-01, -5.8658e-01, 7.1355e-01, -5.007e-01, 1.4773e-01, 0.0),
    10: (-50.0, -1.7872e-01, 1.3463e-01, -6.3432e-03, -5.3163e-01, 7.9132e-01, -4.9988e-01, 1.1703e-01),
    11: (-1.0, -2.1011e-01, 4.1603e-01, -5.7369e-01, 4.3346e-01, -1.9472e-01, 4.8598e-02, -5.1073e-03),
    12: (-78.366, -3.0588e-01, 3.5337e-01, -2.6461e-01, 1.1235e-01, -2.584e-02, 3.0017e-03, -1.3665e-04),
    13: (-15.007, -7.4964e-02, 3.91e-02, -1.688e-02, 4.4952e-03, -7.4417e-04, 6.8519e-05, -2.6161e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-4")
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
