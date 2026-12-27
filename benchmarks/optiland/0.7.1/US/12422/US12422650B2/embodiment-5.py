"""US12422650B2/embodiment-5: miniature camera lens, 5 elements, 1.85 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.85 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.353, 1.15, (1.545, 56.1)),  # 1
    (-1.946, 0.105, None),
    (INF, 0.01, None),  # 3: stop
    (INF, 2.0, (1.945, 17.9)),
    (INF, 0.1, None),  # 5
    (INF, 0.03, None),
    (1.9975, 0.905, (1.544, 56)),
    (-1.9228, -0.28, None),
    (INF, 0.627, None),
    (-4.5696, 0.501, (1.686, 18.4)),  # 10
    (5.7407, 0.27, None),
    (-1.7784, 0.476, (1.566, 37.4)),
    (-5.3623, 0.09, None),
    (1.4208, 0.32, (1.544, 56)),
    (-5.4339, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-10.2388, -3.657477e-01, 8.8943387e-01, -1.7691457e+00, 2.6534226e+00, -2.7098706e+00, 1.6944563e+00, -5.4952526e-01, 6.0301374e-02, 0.0, 0.0),
    2: (-16.5361, -1.7343306e-01, 1.6038426e-01, 2.2072972e+00, -1.5825211e+01, 5.4177317e+01, -1.0628873e+02, 1.1665688e+02, -5.7157539e+01, 0.0, 0.0),
    7: (0.439948, 2.4960449e-02, 2.4168644e-02, -1.7418781e-01, 4.1314743e-01, -7.0933088e-01, 8.3158732e-01, -6.227401e-01, 2.6999888e-01, -5.4001629e-02, 0.0),
    8: (1.34523, 1.7056621e-01, -4.6318746e-01, 1.0935546e+00, -1.1579671e+00, 3.9204771e-02, 1.2902784e+00, -1.3935501e+00, 6.2030832e-01, -1.0355156e-01, 0.0),
    10: (11.376, -1.4569041e-02, -2.0817853e-01, -2.2888153e+00, 9.0334101e+00, -1.009348e+01, -4.7317739e+00, 2.3455935e+01, -2.5103204e+01, 1.2247281e+01, -2.3499111e+00),
    11: (22.4987, -4.9484226e-01, 3.0811858e+00, -7.2797769e+00, -3.6177308e+00, 5.5353879e+01, -1.3311396e+02, 1.6809262e+02, -1.2264563e+02, 4.8799996e+01, -8.1991247e+00),
    12: (-30.0458, -2.2778719e+00, 1.6468866e+01, -5.5287215e+01, 1.1608551e+02, -1.6499086e+02, 1.6165024e+02, -1.0727861e+02, 4.5834363e+01, -1.1321235e+01, 1.2235799e+00),
    13: (4.64039, -1.1006336e+00, 2.0327424e+00, 4.5593064e+00, -2.8118019e+01, 6.3830627e+01, -8.512494e+01, 7.1383172e+01, -3.6988935e+01, 1.081851e+01, -1.3638692e+00),
    14: (-0.759796, 1.580074e+00, -1.1064859e+01, 4.3581282e+01, -1.3052092e+02, 2.6346458e+02, -3.4342319e+02, 2.8586814e+02, -1.4716607e+02, 4.2729428e+01, -5.348056e+00),
    15: (0.0, 2.8242413e+00, -1.0939134e+01, 2.254525e+01, -3.3122098e+01, 3.6411371e+01, -2.778851e+01, 1.3399043e+01, -3.6221372e+00, 4.1696129e-01, -4.8407672e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-5")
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
