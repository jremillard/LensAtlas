"""US8379325B2/embodiment-1: miniature camera lens, 5 elements, 3.22 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.22 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41445, 0.432, (1.544, 55.9)),  # 1
    (-4.6533, -0.017, None),
    (INF, 0.085, None),  # 3: stop
    (-8.2555, 0.245, (1.633, 23.4)),
    (5.6853, 0.399, None),  # 5
    (-1.78544, 0.225, (1.633, 23.4)),
    (-2.2083, 0.256, None),
    (-0.93725, 0.392, (1.544, 55.9)),
    (-1.32643, 0.05, None),
    (1.09798, 0.744, (1.544, 55.9)),  # 10
    (1.12179, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.464, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.220109, -3.50831e-02, -1.65382e-01, 7.12907e-02, -4.93093e-01, -1.58503e-01, 0.0, 0.0),
    2: (-1.19194, -6.54002e-02, -1.48691e-02, -2.9324e-01, 4.47584e-02, 4.56503e-02, 0.0, 0.0),
    4: (-1.0, 2.47996e-02, 2.66687e-01, -4.99135e-01, 7.07399e-01, -1.89334e-02, 0.0, 0.0),
    5: (-13.9142, -3.07437e-02, 3.9802e-02, 2.13379e-02, -7.4304e-01, 5.17121e-01, 0.0, 0.0),
    6: (4.4382, -2.3749e-01, -2.54444e-01, 9.49234e-01, -1.17545e+00, 1.5618e+00, 0.0, 0.0),
    7: (-23.361, -2.20145e-01, -7.47989e-02, 1.61514e-01, 2.41616e-01, 4.21366e-02, 0.0, 0.0),
    8: (-11.8116, 1.97501e-02, -1.54201e-01, -4.69285e-03, 9.71618e-02, -2.87509e-02, -4.24109e-03, 0.0),
    9: (-1.70417, -6.38566e-02, -2.6919e-03, 9.27023e-02, -4.17216e-02, 1.24185e-02, -5.5848e-03, 0.0),
    10: (-8.75883, -2.58551e-01, 1.32994e-01, -2.26425e-02, 1.72591e-04, -2.10626e-03, 8.39326e-04, -5.15434e-05),
    11: (-5.44621, -1.40314e-01, 6.32863e-02, -2.32857e-02, 4.00653e-03, 1.28167e-04, -1.66521e-04, 1.62867e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379325B2/embodiment-1")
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
