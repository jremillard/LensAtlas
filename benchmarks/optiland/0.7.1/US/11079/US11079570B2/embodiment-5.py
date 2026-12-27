"""US11079570B2/embodiment-5: miniature camera lens, 4 elements, 3.76 mm, f/1.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 15000.0
STOP = 1
EPD = 3.76 / 1.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.448, None),  # 1: stop
    (1.316, 0.397, (1.633, 19.4)),
    (0.892, 0.221, None),
    (1.376, 1.275, (1.61, 23.5)),
    (-32.499, 0.34, None),  # 5
    (INF, 0.571, None),
    (-0.905, 0.293, (1.633, 19.4)),
    (-0.785, 0.03, None),
    (1.593, 0.29, (1.633, 19.4)),
    (0.948, 0.7, None),  # 10
    (INF, 0.21, (1.504, 64.2)),
    (INF, 0.574, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.5898, 7.7974e-02, -6.6345e-02, 3.3119e-02, -1.1866e-02, 1.8411e-03, -7.3613e-05, 0.0),
    3: (-1.8046, -1.6232e-01, 1.8106e-01, -1.2677e-01, 4.1293e-02, -6.3806e-03, 3.8773e-04, 0.0),
    4: (-0.57827, -1.2399e-01, 7.0585e-02, -3.288e-02, 3.5068e-03, 9.8603e-04, -1.9163e-04, 0.0),
    5: (-19.598, -1.4321e-02, -1.3615e-02, 1.8875e-02, -1.1007e-02, 2.7903e-03, -2.5454e-04, 0.0),
    7: (-3.0967, 3.2639e-02, -2.1804e-01, 3.5028e-01, -2.4311e-01, 9.073e-02, -1.7511e-02, 1.3825e-03),
    8: (-3.6881, 1.6721e-01, -7.3915e-01, 1.3392e+00, -1.318e+00, 7.7399e-01, -2.5206e-01, 3.5265e-02),
    9: (-13.341, 4.2124e-01, -1.2702e+00, 2.0372e+00, -2.1823e+00, 1.4395e+00, -5.2612e-01, 8.0361e-02),
    10: (-17.821, 4.4921e-01, -1.2129e+00, 1.6898e+00, -1.5088e+00, 8.2003e-01, -2.464e-01, 3.1214e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11079570B2/embodiment-5")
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
