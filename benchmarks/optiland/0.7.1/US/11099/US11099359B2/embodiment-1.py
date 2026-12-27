"""US11099359B2/embodiment-1: miniature camera lens, 5 elements, 3.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.397, None),  # 1: stop
    (1.4604, 0.657, (1.546, 54.11)),
    (6.6742, 0.082, None),
    (7.3483, 0.23, (1.666, 20.37)),
    (3.3613, 0.3023, None),  # 5
    (-113.8785, 0.3382, (1.546, 54.11)),
    (142.7573, 0.1124, None),
    (INF, 0.33, (1.645, 23.53)),
    (INF, 0.3385, None),
    (25.0474, 0.5733, (1.546, 54.11)),  # 10
    (-1.1889, 0.1594, None),
    (-2.8211, 0.4, (1.536, 55.87)),
    (1.3471, 0.5645, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.2924, None),  # 15
    (INF, -0.002102, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.2306, 8.5314e-02, 4.4961e-03, -2.9094e-02, 5.1225e-02, -6.1562e-02, 3.4631e-02, -1.4056e-02),
    3: (-4.5489, -1.1206e-01, 1.1736e-01, -4.7056e-03, -3.0192e-01, 5.0758e-01, -3.7559e-01, 1.0379e-01),
    4: (-2.2629, -1.4857e-01, 3.2858e-01, -3.1003e-01, 2.0958e-01, -5.0749e-02, 0.0, 0.0),
    5: (0.3122, -6.0413e-02, 2.7784e-01, -3.3743e-01, 6.1028e-01, -7.7804e-01, 5.3028e-01, 0.0),
    6: (-68.9, -1.0612e-01, -2.657e-01, 1.4256e+00, -4.7017e+00, 8.5829e+00, -8.3052e+00, 3.3923e+00),
    7: (2.0, -1.4781e-01, -6.1877e-02, -7.5279e-03, 1.1611e-01, -1.5226e-02, -1.2101e-01, 8.8306e-02),
    8: (1.9996, -1.7235e-01, 7.4691e-02, -4.2489e-01, 9.9643e-01, -9.3451e-01, 3.951e-01, -6.2293e-02),
    9: (1.9997, -1.2968e-01, 5.8657e-02, -2.17e-01, 3.9052e-01, -2.8361e-01, 9.4327e-02, -1.2116e-02),
    10: (-68.9, 1.8492e-02, 1.8529e-02, -1.0838e-01, 7.5774e-02, -3.4927e-02, 1.1121e-02, -1.4795e-03),
    11: (-7.2419, -2.5036e-02, 1.9424e-01, -2.1297e-01, 9.3711e-02, -1.9417e-02, 1.7451e-03, -4.0307e-05),
    12: (-1.7061, -6.9717e-02, 2.739e-02, 1.213e-03, -1.4547e-03, 1.2255e-04, 1.4933e-05, -1.9066e-06),
    13: (-11.1092, -1.0563e-01, 5.8639e-02, -2.6657e-02, 7.9612e-03, -1.4633e-03, 1.4673e-04, -6.0272e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-1")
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
