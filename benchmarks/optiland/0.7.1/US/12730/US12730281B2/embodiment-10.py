"""US12730281B2/embodiment-10: camera lens, 4 elements, 19.34 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 19.34 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.26, None),  # 1: stop
    (7.0228, 1.85, (1.744, 44.7)),
    (-12.4474, 0.611, None),
    (-20.7768, 0.32, (1.669, 19.5)),
    (23.7399, 0.077, None),  # 5
    (15.1865, 0.35, (1.669, 19.5)),
    (9.6871, 0.156, None),
    (-9.9717, 0.386, (1.544, 56)),
    (81.1885, 0.95, None),
    (INF, 0.3, None),  # 10
    (INF, 19.084, (1.603, 60.6)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.115, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (-1.15051, 5.6144605e-04, 4.2200183e-05, -1.2827875e-05, 1.2557392e-06, -4.8125377e-08, -2.9406646e-10, 4.0409154e-11, 0.0, 0.0, 0.0),
    3: (5.34666, 8.5272872e-03, -1.6140726e-03, 2.1945485e-04, -1.833474e-05, 9.1589385e-07, -2.5388841e-08, 3.0790101e-10, 0.0, 0.0, 0.0),
    4: (-59.5872, 2.640199e-02, -1.1732207e-02, 2.7403533e-03, -3.7037073e-04, 2.8975174e-05, -1.1022345e-06, -2.338917e-09, 1.7052562e-09, -4.2602359e-11, 0.0),
    5: (44.4045, 1.5169544e-02, -1.4399265e-02, 5.1120714e-03, -6.6200378e-04, -3.9261079e-05, 2.3467299e-05, -3.2064075e-06, 2.1880933e-07, -7.6192394e-09, 1.0670184e-10),
    6: (10.0124, 4.7017084e-03, -1.4629903e-02, 7.6013469e-03, -1.7753482e-03, 2.199986e-04, -1.3836233e-05, 2.5218724e-07, 1.5469153e-08, -6.5540787e-10, 0.0),
    7: (2.59295, 1.4044062e-02, -1.2468603e-02, 5.6590638e-03, -1.6183279e-03, 3.1066871e-04, -3.8885101e-05, 2.9912506e-06, -1.2583763e-07, 2.1554333e-09, 0.0),
    8: (-86.5687, 2.4813054e-02, -4.4340681e-04, 1.8356623e-04, -5.2803345e-04, 2.0499422e-04, -3.7687505e-05, 3.7747607e-06, -1.9829176e-07, 4.2713538e-09, 0.0),
    9: (99.0, 2.7747011e-02, -1.9547907e-03, 1.5107255e-03, -1.0338611e-03, 3.1139638e-04, -5.2079543e-05, 5.0796682e-06, -2.7172444e-07, 6.1732169e-09, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-10")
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
