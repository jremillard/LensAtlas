"""US8441744B2/embodiment-8: miniature camera lens, 4 elements, 4.52 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.52 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.156, None),  # 1: stop
    (1.51376, 0.581, (1.544, 55.9)),
    (2.27171, 0.05, None),
    (2.42764, 0.3, (1.544, 55.9)),
    (25.5508, 0.592, None),  # 5
    (-1.00652, 0.497, (1.632, 23.4)),
    (-1.2481, 0.415, None),
    (-90.9091, 1.221, (1.544, 55.9)),
    (4.234, 1.0, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.26054, -1.75645e-02, -1.76291e-02, 8.42397e-02, -3.36304e-01, 1.9336e-01, 1.39986e-01, -3.32217e-01),
    3: (-1.0, -5.41182e-01, -5.05444e-02, 5.89008e-01, -3.64661e-01, -1.9881e-01, -9.4878e-02, 1.9685e-01),
    4: (-1.0, -5.2017e-01, 9.26788e-02, 6.01068e-01, -2.30388e-01, -1.80203e-01, -5.28204e-01, 5.99525e-01),
    5: (-100.0, -7.18267e-02, 8.84632e-02, 1.68945e-01, -4.21206e-01, 4.08468e-01, 1.53861e-02, -2.09721e-01),
    6: (-4.41241, -5.47287e-01, 6.92075e-01, -5.53837e-01, 2.00526e-01, 1.30715e-01, 1.72759e-01, -3.37538e-01),
    7: (-1.31424, -6.77227e-02, 1.6442e-01, -1.04269e-01, 1.23988e-01, 1.8982e-03, -4.4274e-02, 8.57958e-03),
    8: (-8212.99, -9.73987e-02, 4.7135e-02, -1.12022e-02, 1.01069e-03, 2.90724e-04, -6.09722e-05, -3.43193e-06),
    9: (-1.46087, -8.39283e-02, 2.28579e-02, -4.74492e-03, 4.53985e-04, -5.19948e-06, -1.07951e-06, -1.76875e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441744B2/embodiment-8")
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
