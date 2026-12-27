"""US11385442B2/embodiment-3: wide-angle lens, 7 elements, 2.53 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.53 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.45, 0.2, (1.535, 56.3)),  # 1
    (3.705, 0.638, None),
    (-82.645, 0.43, (1.544, 55.9)),
    (12.308, 0.05, None),
    (INF, 0.05, None),  # 5: stop
    (1.433, 0.745, (1.544, 55.9)),
    (-3.23, 0.207, None),
    (7.028, 0.265, (1.7, 18)),
    (2.198, 0.338, None),
    (3.643, 0.251, (1.583, 30.2)),  # 10
    (3.72, 0.291, None),
    (-2.469, 0.581, (1.544, 55.9)),
    (-0.814, 0.104, None),
    (2.222, 0.417, (1.614, 26)),
    (0.863, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-17.758, 9.2976e-02, -1.0842e-01, 4.8042e-02, -1.5291e-02, 6.9744e-03, -2.3352e-03, 2.8706e-04, 0.0),
    2: (-24.207, 2.0309e-01, -1.5912e-01, 5.1184e-02, -1.1751e-02, 7.9586e-03, 0.0, 0.0, 0.0),
    3: (-1.1069, 1.409e-02, -3.5959e-02, -7.0034e-02, 8.7508e-02, -2.7532e-02, 0.0, 0.0, 0.0),
    4: (-13.405, -2.9834e-01, 3.9728e-01, -5.6486e-01, 4.7432e-01, -1.631e-01, 0.0, 0.0, 0.0),
    6: (-6.9151, -1.6471e-03, 6.2605e-02, -1.8106e-01, 1.6018e-01, -5.3491e-02, 0.0, 0.0, 0.0),
    7: (-4.7548, 6.356e-02, -1.7191e-01, 6.294e-02, 4.1568e-02, -3.082e-02, 0.0, 0.0, 0.0),
    8: (-1.0, 3.1097e-02, -2.3759e-01, 1.7617e-01, 4.0688e-02, -7.1402e-02, 1.4212e-02, 0.0, 0.0),
    9: (1.349, -3.3612e-02, -1.2e-01, 1.1075e-01, -2.958e-02, 2.1955e-03, -3.79e-03, 0.0, 0.0),
    10: (-89.998, -3.7027e-03, -1.7133e-01, 2.5123e-01, -2.5028e-01, 1.496e-01, -3.422e-02, 0.0, 0.0),
    11: (-32.746, -1.3712e-01, 8.8735e-02, -2.4262e-02, -1.806e-01, 2.6566e-01, -1.3461e-01, 2.4087e-02, 0.0),
    12: (1.4333, -1.8759e-02, 2.7565e-01, -4.2638e-01, 2.6023e-01, 8.2735e-02, -1.7558e-01, 7.7434e-02, -1.1527e-02),
    13: (-4.6203, -2.8941e-01, 6.6958e-01, -1.1203e+00, 1.1989e+00, -7.389e-01, 2.6022e-01, -4.9261e-02, 3.911e-03),
    14: (-0.17416, 6.6093e-02, -3.5941e-01, 3.2763e-01, -1.6286e-01, 4.814e-02, -8.3827e-03, 7.9453e-04, -3.1721e-05),
    15: (-3.5272, -3.9117e-02, -4.8931e-02, 4.6729e-02, -1.9501e-02, 4.6009e-03, -6.4072e-04, 4.9456e-05, -1.6342e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11385442B2/embodiment-3")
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
