"""US9880373B2/embodiment-1: miniature camera lens, 4 elements, 6.29 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.29 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.498, None),  # 1: stop
    (1.36, 0.983, (1.515, 56.5)),
    (8.299, 0.255, None),
    (-3.382, 0.24, (1.66, 20.4)),
    (-47.602, 0.081, None),  # 5
    (INF, 0.32, (1.66, 20.4)),
    (INF, 1.505, None),
    (-2.567, 0.32, (1.544, 56)),
    (45.176, 0.216, None),
    (15.059, 0.849, (1.66, 20.4)),  # 10
    (INF, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2001, 6.0246e-02, 1.6751e-02, 4.0725e-03, 3.12e-03, 1.5104e-03, 0.0, 0.0),
    3: (-47.039, 4.8948e-02, -1.0033e-02, -2.2803e-02, -3.8013e-02, 1.1314e-02, 0.0, 0.0),
    4: (-17.27, 4.9917e-02, -2.5978e-01, 3.8058e-01, -6.7434e-01, 6.7813e-01, -2.6045e-01, 0.0),
    5: (-88.668, 1.8884e-02, -4.7281e-01, 1.7524e-01, 4.6336e-01, -5.2948e-01, 1.6669e-01, 0.0),
    6: (0.0, -3.7609e-02, -4.7122e-02, -1.3504e+00, 3.5253e+00, -3.7789e+00, 1.4062e+00, -1.8085e-09),
    7: (0.0, 1.1183e-01, 7.2768e-02, -3.1392e-01, 7.0758e-01, -7.3955e-01, 2.8943e-01, 3.3786e-09),
    8: (-9.689, -3.3992e-02, -2.3472e-02, 2.8505e-02, -1.0816e-02, 2.1598e-03, -2.1961e-04, 8.003e-06),
    9: (-89.997, 4.4171e-02, -5.8044e-02, 2.9257e-02, -9.165e-03, 1.7804e-03, -1.936e-04, 8.8069e-06),
    10: (-1.3963, -3.8242e-03, -1.3674e-04, -1.5358e-03, 1.1265e-05, 1.1704e-04, -1.805e-05, 6.6217e-07),
    11: (0.0, -4.5634e-02, 1.7063e-02, -5.1959e-03, 8.1941e-04, -8.4222e-05, 7.3868e-06, -3.379e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880373B2/embodiment-1")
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
