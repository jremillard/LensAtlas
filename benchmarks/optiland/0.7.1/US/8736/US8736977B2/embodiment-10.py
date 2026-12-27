"""US8736977B2/embodiment-10: miniature camera lens, 5 elements, 3.29 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.29 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.213, None),  # 1: stop
    (1.12309, 0.49, (1.544, 55.9)),
    (38.6144, 0.106, None),
    (-2.94154, 0.24, (1.64, 23.3)),
    (-100.0, 0.346, None),  # 5
    (-16.6072, 0.24, (1.64, 23.3)),
    (-100.0, 0.254, None),
    (-1.72457, 0.538, (1.544, 55.9)),
    (-0.73744, 0.269, None),
    (-5.3511, 0.28, (1.544, 55.9)),  # 10
    (1.12531, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.33, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.38663, 4.78556e-01, -5.27347e-01, 6.40126e-01, -2.56437e-02, -5.19251e-01, -3.31404e-01),
    3: (-1.0, -3.36343e-02, 1.42538e-01, -6.66334e-01, 1.28764e+00, -3.04364e+00, 2.22908e+00),
    4: (-40.8316, -5.80209e-02, 3.15133e-01, 3.30579e-01, -4.36423e+00, 7.91997e+00, -4.23425e+00),
    5: (-1.0, 1.58611e-01, 1.01473e-01, 3.48469e-01, -2.05743e+00, 2.84703e+00, 5.61982e-01),
    6: (-50.0, -4.18885e-01, -4.10713e-01, 9.67847e-01, -1.31361e+00, 3.66405e-01, 0.0),
    7: (-1.0, -3.19619e-01, -1.93207e-01, 4.42386e-01, -2.52851e-01, 2.473e-01, 0.0),
    8: (1.76483, 3.18962e-02, 2.27647e-01, -7.99482e-01, 1.50186e+00, -1.11194e+00, 3.08229e-01),
    9: (-3.38233, -1.97454e-01, 3.73002e-01, -4.24704e-01, 3.28459e-01, -1.18902e-01, 9.30162e-03),
    10: (-90.1868, -5.06295e-02, -5.20851e-02, 4.15798e-02, -4.96994e-03, -1.71257e-03, 3.54485e-04),
    11: (-10.2738, -1.13655e-01, 4.23975e-02, -1.95971e-02, 6.88233e-03, -1.56563e-03, 1.68485e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736977B2/embodiment-10")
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
