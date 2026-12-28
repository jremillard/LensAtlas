"""US9086559B2/embodiment-4: miniature camera lens, 5 elements, 2.66 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.66 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.279, 0.328, (1.544, 55.9)),
    (2.253, 0.236, None),
    (4.645, 0.296, (1.544, 55.9)),
    (9.988, 0.107, None),  # 5
    (25.753, 0.222, (1.543, 56.5)),
    (-68.397, 0.33, None),
    (-1.11, 0.469, (1.535, 55.7)),
    (-0.595, 0.08, None),
    (2.776, 0.477, (1.634, 23.8)),  # 10
    (0.792, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.1821, 3.9889e-01, -5.0708e-01, 6.7577e-01, -7.4494e-01, -1.9498e-01, 1.3416e-01, 0.0),
    3: (1.0265, -8.1548e-02, -3.5305e-01, 3.0859e-01, -2.6797e-01, -2.8897e+00, 1.1015e+00, 0.0),
    4: (-9.1396, -3.6646e-01, 1.9921e-01, -2.1035e+00, -1.027e+00, 4.7506e+00, -3.0842e+00, 2.6001e-08),
    5: (2.0, -6.6684e-01, 5.8616e-01, -2.864e+00, 2.6962e+00, -3.1251e-01, 2.5124e+00, 2.2773e-01),
    6: (2.0, -5.3606e-01, -5.9357e-01, 8.7171e-01, -1.8701e+00, 2.4161e+00, 9.6405e-01, 0.0),
    7: (2.0, 6.074e-02, -1.349e+00, 6.4385e+00, -1.7937e+01, 2.9191e+01, -2.6324e+01, 1.0034e+01),
    8: (-1.1616, -1.1345e-02, 4.6987e-01, -1.5237e-01, -3.1326e-01, 1.9599e-01, -7.4406e-02, 0.0),
    9: (-2.6718, -5.2487e-01, 9.6823e-01, -1.5015e+00, 1.8957e+00, -1.0813e+00, 1.7475e-01, 0.0),
    10: (0.22082, -2.8418e-01, 2.3537e-01, -1.7646e-01, 8.2748e-02, -2.3562e-02, 2.8993e-03, 0.0),
    11: (-6.0658, -1.7122e-01, 1.4653e-01, -9.0667e-02, 3.3076e-02, -6.7279e-03, 5.7796e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9086559B2/embodiment-4")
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
