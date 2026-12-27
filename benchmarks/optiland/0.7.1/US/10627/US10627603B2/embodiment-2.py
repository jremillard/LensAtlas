"""US10627603B2/embodiment-2: miniature camera lens, 6 elements, 7.43 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.43 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.774, None),  # 1: stop
    (2.12, 0.728, (1.544, 55.9)),
    (5.688, 0.372, None),
    (14.497, 0.472, (1.544, 55.9)),
    (-7.858, 0.1, None),  # 5
    (5.07, 0.401, (1.669, 19.5)),
    (2.193, 1.857, None),
    (16.344, 0.731, (1.639, 23.5)),
    (9.035, 0.309, None),
    (-16.229, 0.22, (1.544, 55.9)),  # 10
    (2.505, 0.16, None),
    (3.42, 0.781, (1.669, 19.5)),
    (-87.184, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.616, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.070564, -2.0553e-03, 1.5306e-03, 8.225e-05, -1.19e-05, 7.0417e-05, 0.0, 0.0),
    3: (-6.811, 2.4609e-03, 8.7108e-03, -9.3784e-04, 4.047e-04, -5.5779e-05, 0.0, 0.0),
    4: (48.477, -3.6753e-03, 1.7108e-02, -8.2831e-03, 2.1802e-03, -4.6561e-04, 4.7249e-05, 0.0),
    5: (-21.01, 1.583e-02, -8.392e-03, 2.5236e-03, -8.7586e-04, 2.8334e-04, -6.1466e-05, 0.0),
    6: (-90.0, 5.6476e-02, -1.0298e-01, 1.0206e-01, -6.1202e-02, 2.1328e-02, -3.3648e-03, 0.0),
    7: (-1.173, -2.5498e-02, 1.3918e-02, 3.5532e-03, 1.8913e-03, -8.2129e-04, 0.0, 0.0),
    8: (90.0, -3.669e-02, -1.8283e-02, 1.2511e-02, -5.6473e-03, 6.8904e-04, 0.0, 0.0),
    9: (-35.787, -6.0971e-03, -5.3878e-02, 1.4766e-02, 6.5814e-03, -5.1108e-03, 1.0641e-03, -6.8372e-05),
    10: (64.205, -9.5719e-02, 2.7141e-02, -5.9179e-02, 6.1682e-02, -2.7302e-02, 5.4856e-03, -4.1261e-04),
    11: (-19.837, -1.5565e-01, 1.0287e-01, -5.1997e-02, 1.7757e-02, -3.7951e-03, 4.4959e-04, -2.2406e-05),
    12: (-4.3115, -1.5012e-01, 1.1666e-01, -6.3328e-02, 1.7361e-02, -2.1978e-03, 8.5373e-05, 2.7683e-06),
    13: (-9.9579, -3.9968e-02, 1.8029e-02, -8.9128e-03, 1.6477e-03, 1.6165e-05, -3.2806e-05, 2.3864e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-2")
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
