"""US10310223B2/embodiment-8: miniature camera lens, 6 elements, 8.39 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.39 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.574, 1.245, (1.535, 55.8)),  # 1
    (60.76, 0.069, None),
    (INF, 0.081, None),  # 3: stop
    (-9.49, 0.359, (1.639, 23.3)),
    (-4.391, 0.138, None),  # 5
    (19.285, 0.374, (1.66, 20.4)),
    (2.647, 2.765, None),
    (112.959, 0.68, (1.639, 23.3)),
    (-19.984, 0.171, None),
    (6.954, 0.323, (1.544, 55.9)),  # 10
    (-434.189, 0.349, None),
    (-6.271, 0.35, (1.535, 55.8)),
    (6.025, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.693, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.038598, 1.6885e-04, -9.0468e-06, 3.9299e-06, -3.2166e-06, -6.2665e-07, 0.0, 0.0),
    2: (90.0, -4.0947e-03, 3.5907e-03, -1.2638e-03, 3.022e-04, -2.7291e-05, 0.0, 0.0),
    4: (-90.0, -1.0201e-02, 1.9274e-02, -8.9724e-03, 2.4348e-03, -3.3916e-04, 2.0581e-05, 0.0),
    5: (-22.424, 2.8291e-02, -5.634e-03, 2.3857e-03, -1.1879e-03, 3.4159e-04, -3.2829e-05, 0.0),
    6: (-90.0, 2.6952e-02, -2.2185e-02, 1.0092e-02, -3.3432e-03, 7.7423e-04, -8.2621e-05, 0.0),
    7: (-0.42836, -2.2009e-02, 1.1966e-02, -3.8808e-03, 1.1482e-03, 2.9616e-06, 0.0, 0.0),
    8: (-90.0, -7.7227e-03, 8.0785e-04, -8.2678e-04, 4.3941e-05, 1.6866e-05, 0.0, 0.0),
    9: (71.232, -5.3755e-02, 3.351e-02, -1.5996e-02, 4.6225e-03, -7.9728e-04, 7.1962e-05, -2.22e-06),
    10: (-90.0, -5.6413e-02, 2.9369e-02, -1.1402e-02, 2.2174e-03, -2.3878e-04, 1.2759e-05, -1.4697e-07),
    11: (90.0, -2.3597e-02, 1.4146e-02, -2.3102e-03, -2.6825e-04, 1.4224e-04, -1.6909e-05, 6.1765e-07),
    12: (4.6232, -5.3452e-02, 3.1652e-02, -6.9972e-03, 9.3235e-04, -7.2227e-05, 2.8833e-06, -5.0826e-08),
    13: (-62.04, -3.7789e-02, 1.3903e-02, -3.2624e-03, 4.0942e-04, -3.0726e-05, 2.1033e-06, -1.1447e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-8")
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
