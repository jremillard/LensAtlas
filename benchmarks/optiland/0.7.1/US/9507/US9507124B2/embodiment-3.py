"""US9507124B2/embodiment-3: miniature camera lens, 4 elements, 1.55 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.55 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.986, 0.25, (1.639, 23.5)),  # 1
    (0.625, 1.064, None),
    (INF, 0.07, None),  # 3: stop
    (3.844, 0.783, (1.535, 55.7)),
    (-1.989, 0.224, None),  # 5
    (14.57, 0.559, (1.535, 55.7)),
    (-0.655, 0.07, None),
    (-7.216, 0.255, (1.639, 23.5)),
    (1.216, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.648, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.55452, 7.2576e-01, -1.037e+00, 3.4316e+00, -4.3967e+00, 1.488e+00, 0.0, 0.0),
    2: (-1.8556, 1.8134e+00, 3.6532e-01, 3.9634e+00, -7.879e+00, -7.3464e+00, 0.0, 0.0),
    4: (-52.636, -3.0813e-02, -3.6767e+00, 3.6259e+01, -2.1885e+02, 6.2334e+02, -7.0874e+02, 0.0),
    5: (5.3412, -1.8162e-01, -1.3971e+00, 3.427e+00, -4.5028e+00, 3.9044e+00, -1.7012e+00, 0.0),
    6: (42.763, 1.1845e-02, -1.171e+00, -4.9107e-01, 2.5225e+00, -9.1187e-01, 2.5721e-01, 0.0),
    7: (-6.6275, -7.9599e-02, -2.0887e+00, 5.4114e+00, -6.2735e+00, 2.9616e+00, -1.1138e-01, 0.0),
    8: (68.484, 1.37e+00, -9.5372e+00, 2.3837e+01, -2.7679e+01, 1.1376e+01, 4.5134e+00, -4.0926e+00),
    9: (-8.8786, 5.8125e-01, -3.8754e+00, 9.8604e+00, -1.3766e+01, 1.1082e+01, -4.8026e+00, 8.5274e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507124B2/embodiment-3")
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
