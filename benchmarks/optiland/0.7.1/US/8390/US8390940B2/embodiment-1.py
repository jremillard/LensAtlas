"""US8390940B2/embodiment-1: miniature camera lens, 6 elements, 2.97 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.97 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.37628, 0.496, (1.544, 55.9)),
    (22.9253, 0.122, None),
    (-52.516, 0.2, (1.64, 23.3)),
    (2.49492, 0.107, None),  # 5
    (2.69437, 0.2, (1.64, 23.3)),
    (2.70601, 0.078, None),
    (1.9797, 0.245, (1.544, 55.9)),
    (2.78838, 0.265, None),
    (-4.5106, 0.517, (1.535, 56.3)),  # 10
    (-0.77524, 0.046, None),
    (16.7502, 0.521, (1.535, 56.3)),
    (0.78052, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.305, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.647244, 1.94523e-02, -8.79893e-02, 1.97305e-01, -5.99721e-01, 0.0, 0.0, 0.0),
    3: (-2.0, -9.64344e-02, -3.95194e-01, 1.29192e-01, -2.86778e-02, 0.0, 0.0, 0.0),
    4: (-20.0, -8.56005e-02, -2.69281e-01, -4.72189e-01, 1.71644e+00, -7.09346e-01, 0.0, 0.0),
    5: (2.0, 1.10816e-02, -1.6388e-01, 2.35052e-01, 6.84528e-02, -2.26526e-02, 0.0, 0.0),
    6: (0.480533, -5.321e-02, -1.29643e-01, 2.79626e-02, 1.76936e-01, -9.52055e-02, 0.0, 0.0),
    7: (-2.06385, -1.01733e-01, -1.94636e-02, -4.55105e-02, -9.02067e-03, 1.52751e-01, 0.0, 0.0),
    8: (-1.4218, -2.03176e-01, -1.16115e-02, 3.46698e-02, 5.32974e-03, -1.07578e-02, 0.0, 0.0),
    9: (-1.04593, -9.96412e-02, -1.07564e-01, -1.86919e-02, 3.13214e-02, 2.65311e-02, 0.0, 0.0),
    10: (15.7868, 9.70017e-02, -9.903e-02, 8.27959e-01, -2.55298e+00, 3.5861e+00, -2.59401e+00, 7.65091e-01),
    11: (-3.04631, -8.33805e-02, 6.30231e-02, 3.43915e-01, -3.03342e-01, -6.27815e-02, 1.2434e-01, -3.08456e-02),
    12: (-1.0, -4.1001e-01, 4.75726e-01, -3.56331e-01, 1.81138e-01, -5.80273e-02, 1.06713e-02, -8.54395e-04),
    13: (-5.4874, -2.36448e-01, 2.27698e-01, -1.69339e-01, 8.27418e-02, -2.56154e-02, 4.43684e-03, -3.16521e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8390940B2/embodiment-1")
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
