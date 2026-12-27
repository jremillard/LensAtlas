"""US9733453B2/embodiment-4: miniature camera lens, 6 elements, 5.01 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.01 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.135, 0.867, (1.544, 55.9)),  # 1
    (28.413, 0.076, None),
    (INF, -0.026, None),  # 3: stop
    (4.107, 0.24, (1.64, 23.3)),
    (2.116, 0.412, None),  # 5
    (-27.946, 0.535, (1.544, 55.9)),
    (-25.333, 0.201, None),
    (3.599, 0.497, (1.544, 55.9)),
    (9.735, 0.765, None),
    (-1.224, 0.369, (1.544, 55.9)),  # 10
    (-1.597, 0.05, None),
    (1.794, 1.0, (1.535, 55.7)),
    (1.605, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.505, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.022785, 3.687e-03, -1.4207e-03, 2.7996e-03, -9.1188e-04, -1.0287e-04, 1.2364e-04, 0.0),
    2: (-30.0, -3.1482e-02, 4.6828e-02, -3.4597e-02, 1.2151e-02, -2.4616e-04, -5.8028e-04, 0.0),
    4: (-1.5383, -1.0065e-01, 6.1147e-02, -1.6412e-02, -1.7312e-02, 2.0285e-02, -6.0231e-03, 0.0),
    5: (-4.4543, -1.4482e-02, -1.0406e-03, 2.1903e-02, -2.1535e-02, 8.0771e-03, 0.0, 0.0),
    6: (-30.0, -6.3867e-03, -3.8791e-02, 4.6639e-02, -5.3344e-02, 2.359e-02, 0.0, 0.0),
    7: (3.0, -7.8856e-02, 6.4645e-03, -5.5884e-03, 5.2117e-04, 2.3063e-03, 9.0011e-04, 0.0),
    8: (-0.60829, -6.8743e-02, -1.0825e-02, -2.6535e-03, -1.6006e-03, 1.0115e-03, 1.7511e-03, -6.9981e-04),
    9: (-1.0, 7.6515e-03, -2.5087e-02, 1.7813e-03, 1.9891e-03, -8.3235e-04, 9.0906e-05, 8.433e-06),
    10: (-7.6111, -4.1197e-02, -7.3067e-03, 1.6033e-02, -4.5683e-03, -1.2575e-04, 8.2435e-05, 2.0785e-05),
    11: (-0.56575, 3.8342e-02, -1.9952e-02, 6.1135e-03, 1.3683e-03, -2.0682e-04, -1.2981e-04, 0.0),
    12: (-13.04, -7.887e-02, 2.7434e-02, -1.1677e-02, 3.7974e-03, -6.9518e-04, 6.6459e-05, -2.6706e-06),
    13: (-5.4087, -3.6041e-02, 1.029e-02, -2.738e-03, 4.7626e-04, -5.1947e-05, 3.2537e-06, -8.8821e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733453B2/embodiment-4")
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
