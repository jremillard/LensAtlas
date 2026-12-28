"""US9952410B2/embodiment-13: wide-angle lens, 6 elements, 1.26 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.26 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.397, 0.75, (1.544, 56)),  # 1
    (1.429, 2.333, None),
    (-2.356, 1.418, (1.639, 23.5)),
    (-2.112, 0.277, None),
    (-5.999, 1.155, (1.544, 56)),  # 5
    (-1.541, -0.161, None),
    (INF, 0.404, None),  # 7: stop
    (9.84, 1.0, (1.535, 55.8)),
    (-1.182, 0.142, None),
    (-1.572, 0.394, (1.66, 20.4)),  # 10
    (2.784, 0.097, None),
    (3.429, 0.794, (1.535, 55.8)),
    (-18.009, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.464, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.5067, 1.8523e-03, -6.098e-04, 4.5588e-05, -1.4536e-06, 1.7727e-08, 0.0, 0.0),
    2: (-0.99897, 2.7968e-02, 4.3326e-03, -8.4285e-04, 3.8559e-04, -6.5786e-05, 0.0, 0.0),
    3: (-1.009, 9.4033e-03, 1.661e-02, -1.2685e-02, 3.8411e-03, -3.6039e-04, -1.8237e-05, 0.0),
    4: (-11.852, 2.0131e-02, 3.9954e-02, -3.2638e-02, -5.3449e-03, 1.2335e-02, -3.668e-03, 0.0),
    5: (-45.073, 1.1488e-01, -1.7695e-01, 7.8085e-02, -5.466e-02, 1.061e-02, 0.0, 0.0),
    6: (-9.1882, -1.4912e-01, 1.5852e-01, -3.0815e-01, 3.2488e-01, -1.3145e-01, 0.0, 0.0),
    8: (63.776, 1.8047e-01, -3.3585e-01, 3.9173e-01, -2.6983e-01, 7.225e-02, 0.0, 0.0),
    9: (-1.4405, 2.7146e-01, -7.9709e-01, 1.2827e+00, -1.08e+00, 3.8637e-01, -3.4058e-02, 0.0),
    10: (-0.28689, 2.3973e-01, -1.0513e+00, 2.1046e+00, -2.0275e+00, 8.2107e-01, -8.6728e-02, 0.0),
    11: (-33.563, 1.3813e-01, -4.0044e-01, 6.7138e-01, -5.5588e-01, 2.2408e-01, -3.5365e-02, 0.0),
    12: (-85.535, 1.4187e-01, -2.31e-01, 1.7636e-01, 4.0887e-05, -7.4672e-02, 3.9478e-02, -6.7203e-03),
    13: (-12.828, -2.2624e-02, 3.2624e-02, -2.5116e-02, -8.4841e-03, 1.9054e-02, -8.1071e-03, 1.0435e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-13")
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
