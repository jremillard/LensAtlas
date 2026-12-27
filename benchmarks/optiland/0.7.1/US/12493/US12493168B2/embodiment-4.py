"""US12493168B2/embodiment-4: miniature camera lens, 7 elements, 2.16 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.16 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.2648, 1.0, (1.804, 46.6)),  # 1
    (6.1941, 4.063, None),
    (33.7025, 0.7, (1.729, 54.7)),
    (5.1919, 2.688, None),
    (-55.2886, 3.155, (1.587, 28.3)),  # 5
    (-7.3945, 0.1, None),
    (INF, 7.414, (1.804, 46.6)),
    (INF, 0.548, None),
    (INF, -0.448, None),  # 9: stop
    (3.4889, 1.115, (1.544, 56)),  # 10
    (-5.9629, 0.047, None),
    (6.1283, 0.443, (1.669, 19.5)),
    (2.1899, 0.463, None),
    (4.9979, 1.058, (1.544, 56)),
    (-8.0889, 0.1, None),  # 15
    (INF, 2.032, None),
    (-11.3677, 0.55, (1.587, 28.3)),
    (8.1731, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.461, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    5: (0.0, -7.733824e-04, -4.332684e-05, -1.384279e-06, 3.239565e-07, -3.35306e-08, 1.898887e-09, -3.724777e-11, 1.070993e-11, 0.0, 0.0),
    6: (-0.204355, 6.855372e-04, -4.29386e-05, -5.473096e-07, 8.884316e-07, -1.423036e-07, 1.243412e-08, -5.616649e-10, 0.0, 0.0, 0.0),
    10: (-0.331064, 4.851198e-03, 7.599377e-05, -3.918014e-04, 3.1273e-04, -1.181815e-04, 2.121725e-05, -1.453116e-06, 0.0, 0.0, 0.0),
    11: (4.58236, 3.003814e-02, -1.418554e-02, 5.809671e-03, -1.664432e-03, 3.256102e-04, -3.713572e-05, 1.848594e-06, 0.0, 0.0, 0.0),
    12: (-6.99762, -3.650234e-02, 1.77526e-02, -1.128643e-02, 5.521944e-03, -1.693996e-03, 2.981983e-04, -2.296792e-05, 0.0, 0.0, 0.0),
    13: (-0.054918, -8.100161e-02, 4.427939e-02, -3.078004e-02, 1.833435e-02, -8.371359e-03, 2.741388e-03, -6.022265e-04, 8.005628e-05, -4.938773e-06, 0.0),
    14: (0.0, -1.066564e-02, 1.550347e-03, -2.766715e-04, -6.735838e-04, 6.280387e-04, -2.659327e-04, 5.655521e-05, -4.556922e-06, 0.0, 0.0),
    15: (0.0, -5.082474e-03, 2.71962e-04, -1.536894e-03, 2.251251e-03, -1.981017e-03, 1.071438e-03, -3.629559e-04, 7.53691e-05, -8.784976e-06, 4.47258e-07),
    17: (0.0, -4.047265e-02, -2.476386e-05, 1.627943e-03, -2.824021e-04, -1.616145e-04, 1.130806e-04, -3.151789e-05, 4.768326e-06, -3.827495e-07, 1.273309e-08),
    18: (0.0, -2.809985e-02, -4.263797e-04, 2.2464e-03, -1.04812e-03, 2.89541e-04, -5.31394e-05, 6.543785e-06, -5.20697e-07, 2.420275e-08, -4.983275e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 10, 5: 12, 6: 14, 7: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12493168B2/embodiment-4")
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
