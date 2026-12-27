"""US9417438B2/embodiment-3: wide-angle lens, 5 elements, 1.58 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.58 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.462, 0.277, (1.544, 55.9)),  # 1
    (33.301, 0.394, None),
    (INF, 0.052, None),  # 3: stop
    (-36.618, 0.352, (1.544, 55.9)),
    (-2.406, 0.034, None),  # 5
    (3.303, 0.2, (1.607, 26.6)),
    (1.697, 0.082, None),
    (-6.162, 0.836, (1.544, 55.9)),
    (-0.52, 0.03, None),
    (0.805, 0.25, (1.65, 21.4)),  # 10
    (0.398, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.432, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 3.8309e-01, -2.7933e-01, 4.2121e-01, -5.5448e-01, 5.1758e-01, 1.2208e-01, 0.0),
    2: (-11.374, 4.7248e-01, 7.893e-01, -8.1749e+00, 3.0041e+01, -5.2745e+01, 4.1238e+01, -3.9152e-01),
    4: (-90.0, -1.557e-01, -1.6023e+00, 3.7347e+00, -4.7874e+01, 0.0, 0.0, 0.0),
    5: (-21.843, -2.1609e+00, 8.6007e+00, -5.0131e+01, 1.5592e+02, -2.2602e+02, 0.0, 0.0),
    6: (18.496, -2.7054e+00, 8.4324e+00, -4.4357e+01, 1.3269e+02, -1.5898e+02, 7.0505e+01, -1.1254e+01),
    7: (-19.198, -2.2924e-01, -1.587e+00, 9.8494e+00, -3.141e+01, 4.6718e+01, -2.4655e+01, 0.0),
    8: (23.834, 5.105e-01, -1.8617e+00, 7.5521e+00, -2.1509e+01, 3.0691e+01, -1.6512e+01, 0.0),
    9: (-1.8741, 3.169e-01, -2.7037e+00, 7.6373e+00, -1.2737e+01, 1.2487e+01, -5.0205e+00, 2.8837e-02),
    10: (-9.7261, 2.1926e-02, -1.8322e+00, 4.803e+00, -6.6325e+00, 4.9145e+00, -1.8155e+00, 2.6274e-01),
    11: (-3.5492, -4.712e-01, 4.5931e-01, -2.7123e-01, 4.98e-03, 8.2979e-02, -4.0457e-02, 6.2742e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417438B2/embodiment-3")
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
