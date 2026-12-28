"""US11579410B2/table-1: miniature camera lens, 4 elements, 4.232 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 300.0
STOP = 3
EPD = 4.232 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.366, 0.7136, (1.551, 62.56)),  # 1
    (1.9684, 0.2519, None),
    (INF, -0.193, None),  # 3: stop
    (1.2771, 0.3494, (1.536, 56.11)),
    (1.7442, 0.8192, None),  # 5
    (-4.2915, 0.23, (1.62, 23.53)),
    (-15.7656, 0.6708, None),
    (5.7662, 0.3771, (1.536, 56.11)),
    (2.2676, 0.1298, None),
    (INF, 0.21, (1.517, 64.17)),  # 10
    (INF, 0.4887, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.1854, -1.9839e-02, -8.4294e-02, 3.6992e-01, -1.225e+00, 1.8102e+00, -1.0843e+00, 0.0),
    5: (0.8525, -6.3613e-05, 8.26e-02, -6.333e-01, 1.6688e+00, -2.4604e+00, 1.3448e+00, 0.0),
    6: (-6.5115, -4.0661e-01, -2.8148e-01, 2.9911e+00, -1.3234e+01, 2.8547e+01, -2.8479e+01, 8.8405e+00),
    7: (1.0, -3.6911e-01, 5.7703e-01, -1.2182e+00, 2.5685e+00, -3.4113e+00, 3.1258e+00, -1.384e+00),
    8: (-94.4383, -4.873e-01, 4.9842e-01, -4.6301e-01, 2.7327e-01, -4.6194e-02, -1.7735e-02, 5.6537e-03),
    9: (-46.6667, -1.9899e-01, -8.2427e-02, 3.3586e-01, -4.2287e-01, 2.754e-01, -9.3482e-02, 1.3054e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11579410B2/table-1")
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
