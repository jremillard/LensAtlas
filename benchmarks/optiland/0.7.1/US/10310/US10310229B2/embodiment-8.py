"""US10310229B2/embodiment-8: miniature camera lens, 6 elements, 4.28 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.28 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.795, 0.265, (1.583, 30.2)),  # 1
    (1.418, 0.035, None),
    (1.309, 0.758, (1.544, 55.9)),
    (122.525, 0.026, None),
    (INF, 0.035, None),  # 5: stop
    (19.595, 0.2, (1.65, 21.5)),
    (3.297, 0.381, None),
    (6.972, 0.29, (1.671, 19.3)),
    (13.421, 0.494, None),
    (-8.62, 0.316, (1.639, 23.3)),  # 10
    (170.268, 0.188, None),
    (2.882, 1.164, (1.534, 55.9)),
    (2.241, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.385, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.22911, -3.2655e-02, 6.805e-03, -3.8921e-02, 3.9149e-02, -1.6275e-02, 2.4824e-03, 0.0),
    2: (-1.1972, -7.2102e-02, -5.717e-02, 6.3257e-02, 1.2398e-02, -2.7242e-02, 7.285e-03, 0.0),
    3: (-1.1414, -2.4477e-02, -2.9979e-02, 5.9378e-02, -4.5797e-03, -9.3001e-03, 5.3822e-06, 0.0),
    4: (-89.099, -2.5372e-02, 1.2543e-01, -2.7533e-01, 3.1034e-01, -1.7889e-01, 4.0746e-02, 0.0),
    6: (-90.0, -9.2332e-02, 2.8132e-01, -4.4445e-01, 4.9906e-01, -3.1222e-01, 8.4554e-02, 0.0),
    7: (-20.766, 9.0069e-05, 2.0766e-01, -4.3049e-01, 7.8811e-01, -7.6371e-01, 3.147e-01, 0.0),
    8: (-77.796, -5.0373e-02, -5.5653e-02, 1.5263e-01, -2.9563e-01, 3.0878e-01, -1.4333e-01, 1.7736e-02),
    9: (20.0, -4.923e-02, -6.9216e-02, 1.4149e-01, -1.8699e-01, 1.3184e-01, -3.4294e-02, 0.0),
    10: (-1.0, -6.1646e-02, -4.3724e-02, 2.8016e-01, -7.6215e-01, 8.7646e-01, -4.9892e-01, 1.104e-01),
    11: (-1.0, -2.9593e-01, 4.6579e-01, -5.683e-01, 4.2609e-01, -1.9677e-01, 4.8853e-02, -4.7857e-03),
    12: (-49.38, -1.713e-01, 9.1456e-02, -2.8773e-02, 5.8887e-03, -7.9978e-04, 7.4563e-05, -3.8441e-06),
    13: (-6.4901, -5.637e-02, 1.8515e-02, -4.7948e-03, 7.5961e-04, -6.9875e-05, 2.7436e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-8")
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
