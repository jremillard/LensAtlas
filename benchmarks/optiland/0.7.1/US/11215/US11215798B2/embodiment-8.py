"""US11215798B2/embodiment-8: miniature camera lens, 6 elements, 5.22 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 1
EPD = 5.22 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.143, None),  # 1: stop
    (3.286, 1.333, (1.535, 57.2)),
    (-6.086, 0.138, None),
    (INF, -0.055, None),
    (14.24, 0.157, (1.69, 16.5)),  # 5
    (5.944, 0.494, None),
    (8.392, 0.219, (1.614, 26)),
    (5.932, 0.36, None),
    (-4.045, 0.443, (1.69, 16.5)),
    (-4.373, 0.066, None),  # 10
    (1.817, 0.519, (1.535, 57.2)),
    (2.039, 0.713, None),
    (4.148, 0.813, (1.535, 57.2)),
    (1.986, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-7.9274, 1.3526e-02, -1.4863e-02, -4.8826e-03, 1.809e-02, -1.9493e-02, 8.9273e-03, -1.5176e-03, 0.0, 0.0),
    3: (-30.964, -7.3183e-02, 5.9026e-02, -6.4595e-02, 3.5521e-02, -4.3888e-03, -3.1361e-03, 8.8359e-04, 0.0, 0.0),
    5: (-21.752, 1.2913e-02, 7.9927e-02, -1.4611e-01, 1.172e-01, -4.2217e-02, 5.7652e-03, 0.0, 0.0, 0.0),
    6: (-8.0473, 4.0334e-02, 4.4171e-02, -8.9044e-02, 6.3109e-02, -1.7949e-02, 1.846e-03, 0.0, 0.0, 0.0),
    7: (-3.1379, -6.2544e-02, -1.458e-01, 2.8325e-01, -2.3348e-01, 9.3015e-02, -1.3831e-02, 0.0, 0.0, 0.0),
    8: (-0.75498, 1.7234e-02, -2.3004e-01, 2.7549e-01, -1.6857e-01, 5.0382e-02, -4.997e-03, -1.2779e-04, 0.0, 0.0),
    9: (-12.641, 2.915e-01, -3.4082e-01, 2.2426e-01, -8.9761e-02, 1.8507e-02, -1.5636e-03, 1.9636e-05, 0.0, 0.0),
    10: (-99.0, 1.594e-01, -1.9862e-01, 1.2884e-01, -4.9962e-02, 1.0527e-02, -1.0174e-03, 2.167e-05, 1.2282e-06, 0.0),
    11: (-0.902, -1.8391e-02, -8.5083e-02, 9.4167e-02, -6.779e-02, 3.0536e-02, -8.5054e-03, 1.41e-03, -1.2624e-04, 4.6673e-06),
    12: (-14.803, 4.8287e-02, -3.0499e-02, 3.119e-03, 1.5131e-03, -5.8931e-04, 9.6374e-05, -8.5274e-06, 3.9532e-07, -7.4847e-09),
    13: (-0.5779, -1.3387e-01, 3.1151e-02, -3.1639e-03, 1.0008e-04, 9.4033e-06, -1.2416e-06, 7.0787e-08, -2.3568e-09, 3.5647e-11),
    14: (-1.0312, -1.2864e-01, 4.1449e-02, -1.112e-02, 2.1655e-03, -2.8383e-04, 2.3843e-05, -1.2194e-06, 3.4513e-08, -4.1571e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215798B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
