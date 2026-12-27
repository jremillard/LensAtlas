"""US10025072B2/embodiment-1: wide-angle lens, 6 elements, 2.03 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.03 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.006, None),  # 1: stop
    (2.954, 0.299, (1.584, 28.2)),
    (6.996, 0.062, None),
    (3.609, 0.331, (1.545, 56)),
    (-6.695, -0.156, None),  # 5
    (INF, 0.274, None),
    (-12.511, 0.21, (1.671, 19.5)),
    (5.102, 0.1, None),
    (-1.638, 0.603, (1.545, 56)),
    (-0.664, 0.03, None),  # 10
    (-4.61, 0.3, (1.671, 19.5)),
    (4.732, 0.03, None),
    (0.696, 0.35, (1.584, 28.2)),
    (0.602, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5111, -1.5784e-01, -3.4614e-01, 1.1619e+00, -5.7158e+00, 0.0, 0.0, 0.0),
    3: (-81.049, -4.1843e-01, -1.5914e+00, 2.1085e+00, -5.952e+00, 0.0, 0.0, 0.0),
    4: (-7.6096, -3.1754e-01, -4.6271e-01, -9.3059e+00, 3.2854e+01, -6.5941e+01, 0.0, 0.0),
    5: (-90.0, -3.9008e-01, -4.3822e-01, -1.8943e+00, 1.1418e+00, 3.4149e-01, 0.0, 0.0),
    7: (-46.162, -1.0278e+00, -7.6196e-01, -5.624e+00, 2.7497e+01, -3.1508e+01, 1.0863e+01, 0.0),
    8: (-1.0, -4.0936e-01, -8.1838e-01, 2.0873e+00, -1.5944e+00, 5.5749e-01, -8.3733e-02, 0.0),
    9: (-19.892, -5.9598e-01, 2.4856e+00, -6.116e+00, 8.5726e+00, -6.1872e+00, 2.1261e+00, -2.7616e-01),
    10: (-1.8373, -2.4243e-01, 1.8352e-01, -2.0417e-01, 3.5809e-01, 1.7326e-01, -3.3936e-01, 9.2511e-02),
    11: (-1.0, 5.3068e-01, -6.5932e-01, 5.0037e-01, -2.6431e-01, 9.0821e-02, -1.8692e-02, 1.6729e-03),
    12: (-90.0, 1.4421e-01, -1.9745e-01, 1.5863e-01, -8.1182e-02, 2.4594e-02, -3.9872e-03, 2.5989e-04),
    13: (-2.333, -2.1208e-01, -1.3905e-01, 2.1909e-01, -1.0374e-01, 2.4351e-02, -2.8753e-03, 1.3453e-04),
    14: (-1.813, -3.7782e-01, 2.4068e-01, -9.6948e-02, 2.4123e-02, -3.4287e-03, 2.385e-04, -5.6541e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025072B2/embodiment-1")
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
