"""US9348117B1/embodiment-1: miniature camera lens, 5 elements, 3.74 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.74 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.317, None),  # 1: stop
    (1.441, 0.677, (1.544, 55.9)),
    (14.495, 0.037, None),
    (7.53, 0.25, (1.639, 23.5)),
    (2.33, 0.385, None),  # 5
    (10.837, 0.27, (1.639, 23.5)),
    (9.073, 0.251, None),
    (-4.374, 0.753, (1.544, 55.9)),
    (-1.036, 0.393, None),
    (-6.757, 0.309, (1.544, 55.9)),  # 10
    (1.446, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.455, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.394, 1.8141e-01, -9.3665e-02, 1.6431e-01, -3.5183e-01, 4.619e-01, -2.4315e-01, 0.0),
    3: (-14.812, -2.8851e-01, 8.971e-01, -1.1693e+00, 3.3751e-01, 3.0442e-01, -2.15e-01, 0.0),
    4: (-48.583, -3.5954e-01, 1.2212e+00, -1.7771e+00, 1.0608e+00, -2.4494e-01, 0.0, 0.0),
    5: (-17.428, 4.1942e-02, 2.5207e-01, -1.7041e-01, -1.3611e-01, 2.1872e-01, 0.0, 0.0),
    6: (-3.3227, -2.9512e-01, 1.9462e-01, -3.6206e-01, 4.5648e-01, -1.77e-01, 8.0172e-03, 0.0),
    7: (-43.086, -2.3886e-01, 1.8504e-01, -2.3038e-01, 2.1156e-01, -6.8044e-02, 5.5731e-03, -5.8551e-04),
    8: (-2.0953, -5.4352e-02, 1.0867e-01, -3.7278e-02, -2.6711e-03, 3.0561e-03, -3.9999e-04, 0.0),
    9: (-2.5465, -2.5219e-02, -1.8432e-02, 7.0124e-02, -1.9049e-02, -8.8239e-03, 4.6844e-03, -7.6309e-05),
    10: (0.93168, -1.6629e-01, 1.596e-01, -1.0975e-01, 4.8048e-02, -1.1787e-02, 1.4916e-03, 0.0),
    11: (-9.8572, -1.1859e-01, 7.5663e-02, -3.8492e-02, 1.233e-02, -2.3884e-03, 2.5424e-04, -1.1222e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348117B1/embodiment-1")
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
