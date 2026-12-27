"""US9581789B2/embodiment-7: miniature camera lens, 5 elements, 5.6 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.6 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.442, 0.788, (1.544, 55.9)),  # 1
    (-29.749, 0.04, None),
    (-10.288, 0.3, (1.64, 23.3)),
    (-9.231, 0.0, None),
    (INF, 0.23, None),  # 5: stop
    (-2.086, 0.95, (1.65, 21.4)),
    (-5.508, 0.031, None),
    (21.019, 0.18, (1.544, 55.9)),
    (5.513, 1.077, None),
    (-2.118, 0.394, (1.544, 55.9)),  # 10
    (-5.605, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.753, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.7127, 2.5847e-01, -2.4854e-01, 2.4517e-01, -1.9644e-01, 9.1573e-02, -2.7622e-02),
    2: (-52.281, -1.0151e-01, 1.2157e-01, -3.7558e-02, -8.1387e-02, 5.2471e-02, -8.7886e-03),
    3: (90.0, -2.6998e-02, 1.5718e-01, 6.1159e-01, -2.5595e+00, 3.514e+00, -1.7306e+00),
    4: (88.287, 9.6634e-02, -5.7996e-02, 1.0863e+00, -5.3241e+00, 9.3055e+00, -6.0383e+00),
    6: (-13.85, -1.5136e-01, 1.2834e-01, -4.672e-01, 8.6315e-01, -1.0375e+00, 0.0),
    7: (-90.0, -3.4674e-01, 1.4297e+00, -3.6383e+00, 4.903e+00, -2.4175e+00, 0.0),
    8: (-90.0, -2.55e-01, 1.1732e+00, -2.7297e+00, 1.7106e+00, 1.699e+00, -1.7889e+00),
    9: (-26.543, 1.6162e-01, 1.9118e-01, -9.5181e-01, 1.1926e+00, -6.6192e-01, 1.4074e-01),
    10: (-18.953, -1.8816e-01, 1.7532e-01, -5.4352e-02, 1.4108e-03, -1.8336e-03, 1.139e-03),
    11: (-75.487, -8.2623e-02, 1.7771e-02, 1.4054e-02, -9.8563e-03, 1.7924e-03, -1.3997e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-7")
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
