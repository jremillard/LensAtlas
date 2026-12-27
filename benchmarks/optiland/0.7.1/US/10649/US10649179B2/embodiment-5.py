"""US10649179B2/embodiment-5: wide-angle lens, 6 elements, 1.77 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.77 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.046, 0.28, (1.545, 56.1)),  # 1
    (1.097, 0.458, None),
    (INF, -0.183, None),
    (1.014, 0.458, (1.566, 37.6)),
    (2.5, 0.26, None),  # 5
    (INF, 0.04, None),  # 6: stop
    (74.973, 0.36, (1.545, 56.1)),
    (-1.962, 0.118, None),
    (2.25, 0.572, (1.545, 56.1)),
    (-1.087, 0.084, None),  # 10
    (-0.601, 0.27, (1.639, 23.5)),
    (-1.664, 0.3, None),
    (1.073, 0.75, (1.544, 56)),
    (1.283, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.543, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 1.9958e-01, -1.4646e-01, 9.1338e-02, -3.7156e-02, 8.6125e-03, -8.4514e-04, 0.0),
    2: (-6.7824, 4.9078e-01, -5.299e-01, 5.9621e-01, -1.6839e-01, -1.2035e-01, 5.1698e-02, 0.0),
    4: (-2.7807, -1.2761e-02, -1.4096e-01, 1.4623e-01, -3.9593e-02, 0.0, 0.0, 0.0),
    5: (-8.5071, 8.552e-02, 1.4145e-01, -9.3943e-01, 3.9558e+00, -2.3031e+00, 0.0, 0.0),
    7: (-99.0, -3.3575e-01, -5.707e-01, -7.7578e-01, -2.1305e+00, -1.2282e+01, 0.0, 0.0),
    8: (0.077183, -1.161e+00, 2.1851e+00, -7.4686e+00, 1.4907e+01, -2.016e+01, 0.0, 0.0),
    9: (-1.2838, -8.5623e-01, 1.5923e+00, -4.4442e+00, 1.3747e+01, -2.2508e+01, 1.3336e+01, 0.0),
    10: (-2.0557, 2.4577e-01, -3.2781e+00, 1.4201e+01, -3.3103e+01, 3.7104e+01, -1.6515e+01, 0.0),
    11: (-1.3069, 1.1845e+00, -3.2385e+00, 1.0468e+01, -2.4324e+01, 2.6424e+01, -1.0839e+01, 0.0),
    12: (-5.0307, 7.7241e-02, 1.3149e+00, -3.2483e+00, 3.5185e+00, -1.9717e+00, 5.4986e-01, -6.0177e-02),
    13: (-8.8644, -1.08e-01, 2.6347e-03, 5.6587e-02, -6.3255e-02, 3.2341e-02, -7.7456e-03, 7.0213e-04),
    14: (-6.6989, -7.5411e-02, 2.8305e-02, -1.1975e-02, 3.3015e-03, -7.3105e-04, 1.024e-04, -6.7178e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-5")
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
