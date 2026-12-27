"""US12687698B2/embodiment-9: miniature camera lens, 8 elements, 1.19 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.19 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.4776, 1.834, (1.761, 50.7)),  # 1
    (3.4536, 2.091, None),
    (10.5568, 0.6, (1.729, 54.7)),
    (2.3401, 2.098, None),
    (-1.4913, 0.454, (1.544, 56)),  # 5
    (-2.4128, 0.05, None),
    (3.0659, 0.995, (1.693, 53.2)),
    (-18.1001, 0.392, None),
    (INF, -0.126, None),  # 9: stop
    (1.9416, 1.127, (1.669, 19.5)),  # 10
    (0.909, 0.031, (1.485, 53.2)),
    (1.0225, 1.784, (1.544, 56)),
    (-1.6204, -0.35, None),
    (INF, 0.4, None),
    (6.1009, 0.36, (1.669, 19.5)),  # 15
    (1.774, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    5: (-2.89743, -8.3521727e-02, 9.7675693e-02, -5.6745438e-02, 9.2861758e-03, 8.1244415e-03, -5.5128891e-03, 1.3724505e-03, -1.2812311e-04, 0.0),
    6: (-7.10192, -1.2084973e-03, 4.3119629e-02, -1.669235e-02, -1.205023e-02, 1.505586e-02, -6.8153499e-03, 1.4911683e-03, -1.3011332e-04, 0.0),
    7: (0.343126, 3.8742629e-02, -1.9400191e-02, 8.4767197e-03, -2.441336e-03, 7.2752841e-05, 0.0, 0.0, 0.0, 0.0),
    8: (-79.7495, -5.785889e-02, 5.4222162e-02, -2.7251261e-02, 6.4121994e-03, -6.6553444e-04, 0.0, 0.0, 0.0, 0.0),
    10: (-9.97964, 7.8074468e-02, -1.245616e-01, 1.5117122e-01, -1.2687744e-01, 4.9092305e-02, -3.7284028e-03, 0.0, 0.0, 0.0),
    11: (-2.2968, 3.7352847e-01, -2.5865678e-01, -1.1480648e+00, 3.6934771e+00, -4.7585911e+00, 3.1573819e+00, -1.0647092e+00, 1.4387739e-01, 0.0),
    12: (-0.947489, 5.4092804e-01, -6.7363615e-01, -2.4006298e+00, 8.3669733e+00, -1.0879588e+01, 7.2182415e+00, -2.4422512e+00, 0.0, 0.0),
    13: (-7.26274, -8.4120972e-02, 1.6857959e-01, -2.292811e-01, 1.8819082e-01, -9.7735207e-02, 2.8709929e-02, -3.3855026e-03, 3.3516124e-01, 0.0),
    15: (11.9544, -2.6550604e-01, 3.2111639e-01, -4.2870887e-01, 3.9882567e-01, -2.6224783e-01, 1.0892515e-01, -2.504766e-02, 2.3660442e-03, 0.0),
    16: (-5.79503, -2.7507328e-01, 3.6635098e-01, -4.3334501e-01, 3.7125765e-01, -2.2435228e-01, 9.1618891e-02, -2.3803661e-02, 3.5244163e-03, -2.2521948e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687698B2/embodiment-9")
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
