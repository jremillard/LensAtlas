"""US8441746B2/embodiment-5: miniature camera lens, 6 elements, 0.97 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.97 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.958, 1.17, (1.804, 46.6)),  # 1
    (2.638, 1.933, None),
    (-5.2304, 3.349, (1.633, 23.4)),
    (-2.30201, 0.161, None),
    (INF, 0.129, None),  # 5: stop
    (-1.25437, 0.45, (1.53, 55.8)),
    (-9.8235, 0.1, None),
    (1.35226, 1.269, (1.53, 55.8)),
    (-0.82452, 0.166, None),
    (-0.69618, 0.367, (1.633, 23.4)),  # 10
    (14.2136, 0.1, None),
    (5.2461, 1.859, (1.544, 55.9)),
    (-0.95445, 0.506, None),
    (INF, 0.2, (1.516, 64.1)),
    (INF, 0.372, None),  # 15
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.219, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-80.0, -1.3088e-02, 1.74284e-03, -5.60568e-05, -2.44493e-06, 2.33217e-19),
    4: (-22.4775, -5.34903e-02, 1.36078e-01, -1.26551e-01, 4.79505e-02, 2.33965e-19),
    6: (-10.9158, 2.20476e-02, -2.72723e-02, 2.13114e-01, -5.70982e-01, 2.33965e-19),
    7: (-78.0387, -1.01996e-01, -2.4991e-04, -6.20836e-02, 2.13204e-02, 2.33965e-19),
    8: (-7.57097, -3.44609e-02, -1.48739e-02, -2.49418e-02, -1.78498e-02, 2.33965e-19),
    9: (-2.94387, 1.53297e-03, -2.94583e-02, -4.12885e-03, -4.03114e-03, 2.33965e-19),
    10: (-2.32809, 1.8218e-02, 6.2664e-04, -2.51547e-03, 9.65246e-04, 2.33965e-19),
    11: (58.8958, 7.2794e-03, 3.06996e-03, -1.83382e-03, -4.41455e-04, 0.0),
    12: (0.761182, -5.47247e-04, -6.81946e-03, 3.36934e-03, -5.74345e-04, 0.0),
    13: (-1.86996, 1.42503e-02, 2.03207e-03, -2.42929e-03, 5.71262e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441746B2/embodiment-5")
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
