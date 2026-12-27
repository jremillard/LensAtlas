"""US12681273B2/embodiment-2: wide-angle lens, 8 elements, 2.74 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.74 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.7931, 0.723, (1.713, 53.8)),  # 1
    (2.2018, 1.346, None),
    (12.4591, 0.51, (1.671, 19.5)),
    (-21.3134, 0.16, None),
    (INF, 0.225, None),  # 5
    (-3.6351, 0.961, (1.587, 28.3)),
    (-5.2904, 0.787, None),
    (INF, 0.1, None),  # 8: stop
    (-14.71, 1.321, (1.743, 49.2)),
    (-3.384, 0.797, None),  # 10
    (INF, 0.0, None),
    (5.6926, 2.096, (1.545, 56)),
    (-1.7851, 0.031, (1.485, 53.2)),
    (-1.8167, 1.744, (1.671, 19.5)),
    (-6.2111, 1.405, None),  # 15
    (7.9389, 0.5, (1.566, 37.4)),
    (4.4466, 0.144, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.097, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (43.4845, 4.402179e-02, -7.982766e-03, 3.916888e-03, -3.786498e-03, 2.278699e-03, -8.368653e-04, 1.12619e-04),
    4: (90.0, 7.254236e-02, -1.65301e-02, 1.039855e-02, -9.490568e-03, 6.595741e-03, -2.994799e-03, 5.405926e-04),
    6: (-1.21787, 5.555651e-02, -2.756774e-02, 2.570082e-02, -1.92222e-02, 1.049711e-02, -3.475686e-03, 5.20212e-04),
    7: (-3.86495, 3.719164e-02, -9.476634e-03, 1.264976e-02, -1.092817e-02, 6.83543e-03, -2.439148e-03, 4.053719e-04),
    9: (85.0189, 1.214166e-02, -4.641774e-03, 8.768388e-04, -1.7047e-04, 6.184723e-17, 0.0, 0.0),
    10: (0.198714, -6.036195e-04, -2.190703e-03, 8.577967e-05, 1.569983e-05, -2.349006e-05, 0.0, 0.0),
    12: (-4.53976, 2.512325e-03, -1.275622e-03, 7.708265e-05, 1.62002e-04, -9.262891e-05, 2.523901e-05, -2.984518e-06),
    13: (-0.814165, 1.336288e-01, -2.411011e-01, 2.308995e-01, -1.252628e-01, 3.880401e-02, -6.381877e-03, 4.319909e-04),
    14: (-0.652283, 6.112604e-02, -8.338957e-02, 7.979849e-02, -4.335554e-02, 1.342186e-02, -2.218527e-03, 1.524794e-04),
    15: (-32.5951, -1.059554e-02, 5.772006e-03, -1.716712e-03, 3.63655e-04, -5.065448e-05, 4.044475e-06, -1.308798e-07),
    16: (-90.0, -2.076297e-02, -4.867577e-03, 3.062882e-03, -8.325997e-04, 1.250499e-04, -9.476551e-06, 2.777192e-07),
    17: (-15.0886, -2.205278e-02, 4.611002e-04, 3.268054e-04, -1.020184e-04, 1.174604e-05, -4.026856e-07, -7.084553e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681273B2/embodiment-2")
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
