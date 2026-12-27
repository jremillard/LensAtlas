"""US10539804B2/embodiment-2: miniature camera lens, 5 elements, 3.87 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.339, None),  # 1: stop
    (1.434, 0.627, (1.545, 56)),
    (7.017, 0.075, None),
    (11.905, 0.23, (1.66, 20.4)),
    (3.23, 0.176, None),  # 5
    (INF, 0.173, None),
    (25.368, 0.334, (1.566, 37.4)),
    (-200.0, 0.501, None),
    (-7.132, 0.558, (1.544, 56)),
    (-1.34, 0.479, None),  # 10
    (-3.147, 0.344, (1.534, 55.9)),
    (1.949, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.087708, 4.2185e-03, -1.0722e-02, 1.0134e-01, -2.8109e-01, 3.3367e-01, -1.59e-01, 0.0),
    3: (-42.074, -1.6384e-01, 2.8299e-01, -2.0133e-01, -4.0737e-03, 7.7646e-03, 0.0, 0.0),
    4: (7.9293, -2.6008e-01, 6.6482e-01, -6.7146e-01, 3.0151e-01, -4.2762e-02, 0.0, 0.0),
    5: (-7.0051, -9.3578e-02, 4.6345e-01, -4.0513e-01, 1.165e-01, 1.0293e-01, 0.0, 0.0),
    7: (48.844, -2.2593e-01, -7.7557e-02, 3.132e-01, -6.2329e-01, 3.7296e-01, 0.0, 0.0),
    8: (-99.0, -1.9162e-01, 4.9255e-02, -2.6034e-01, 4.9982e-01, -5.0712e-01, 2.1081e-01, 0.0),
    9: (5.0073, -4.5721e-02, -3.8277e-02, 2.9436e-02, -4.8924e-02, 3.4284e-02, -6.8793e-03, 0.0),
    10: (-7.5305, -2.3159e-01, 3.1239e-01, -3.282e-01, 2.2435e-01, -8.6701e-02, 1.738e-02, -1.4194e-03),
    11: (-1.0912, -1.2042e-01, 8.9331e-02, -2.9881e-02, 6.3476e-03, -8.6531e-04, 6.8309e-05, -2.3534e-06),
    12: (-14.157, -8.012e-02, 3.6782e-02, -1.2075e-02, 2.3735e-03, -2.7878e-04, 1.8892e-05, -5.7559e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539804B2/embodiment-2")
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
