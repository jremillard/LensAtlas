"""US7920340B2/embodiment-5: miniature camera lens, 4 elements, 6.28 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.28 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.308, None),  # 1: stop
    (1.8976, 1.006, (1.544, 55.9)),
    (-6.3671, 0.05, None),
    (-5.1851, 0.376, (1.621, 24.4)),
    (9.3971, 0.804, None),  # 5
    (-1.88781, 1.568, (1.544, 55.9)),
    (-1.68263, 0.596, None),
    (-10.2259, 0.831, (1.53, 55.8)),
    (4.0283, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.263432, 2.87296e-03, -1.61869e-02, 1.8088e-02, -1.54412e-02, 0.0, 0.0, 0.0),
    3: (-126.356, -4.05955e-02, -1.57366e-02, 1.91887e-03, -2.05296e-03, 0.0, 0.0, 0.0),
    4: (-83.1854, 2.00227e-02, -8.5415e-03, 4.17556e-03, 3.85904e-03, 0.0, 0.0, 0.0),
    5: (38.1373, 7.7139e-02, 4.07638e-03, -8.38807e-03, 2.25277e-02, 0.0, 0.0, 0.0),
    6: (-1.22189, -5.6532e-02, -8.24281e-03, -3.54986e-03, 2.69981e-03, -4.71782e-04, -2.35259e-05, 1.45228e-04),
    7: (-0.808541, 1.45001e-02, -3.34731e-03, 9.79183e-04, 1.59425e-04, 3.4293e-05, -4.78806e-06, -3.13716e-06),
    8: (-26.733, -2.01101e-02, 3.93e-03, -1.56921e-04, -1.64668e-05, 5.97365e-07, 1.97774e-07, -2.31158e-08),
    9: (-17.4675, -1.99713e-02, 2.45348e-03, -2.61699e-04, 1.18161e-05, 3.23051e-07, -1.15837e-08, -2.79801e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7920340B2/embodiment-5")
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
