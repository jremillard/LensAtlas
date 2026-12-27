"""US9488807B2/embodiment-5: miniature camera lens, 5 elements, 5.65 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.65 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.48, None),  # 1: stop
    (2.311, 1.685, (1.544, 55.9)),
    (3.773, 0.05, None),
    (2.006, 0.363, (1.639, 23.5)),
    (1.977, 0.803, None),  # 5
    (-21.162, 1.214, (1.544, 55.9)),
    (-3.651, 0.05, None),
    (67.4, 0.957, (1.639, 23.5)),
    (-3.57, 0.33, None),
    (-1.711, 0.55, (1.53, 55.8)),  # 10
    (4.985, 0.2, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.607, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9403, 1.7482e-02, 7.7984e-03, -1.7762e-02, 2.0927e-02, -1.3221e-02, 4.2837e-03, -5.6737e-04),
    3: (-13.221, -6.1176e-01, 1.2415e+00, -1.5216e+00, 1.1461e+00, -5.1905e-01, 1.2887e-01, -1.3436e-02),
    4: (-19.419, -4.5492e-01, 7.9956e-01, -7.7788e-01, 3.8269e-01, -5.9857e-02, -1.9622e-02, 6.507e-03),
    5: (-9.7088, -3.085e-02, -1.718e-02, 2.8611e-01, -4.9527e-01, 3.9416e-01, -1.5435e-01, 2.413e-02),
    6: (1.639, -2.9968e-02, -1.3553e-02, 4.2687e-02, -3.0015e-02, 1.1503e-02, -3.0164e-03, 3.4319e-04),
    7: (-76.328, -4.7885e-01, 5.5198e-01, -3.8352e-01, 1.7731e-01, -5.0174e-02, 7.6078e-03, -4.705e-04),
    8: (90.0, -2.6929e-01, 2.3373e-01, -1.0399e-01, 2.7983e-02, -4.4803e-03, 3.6823e-04, -1.1946e-05),
    9: (-0.16702, 9.8316e-02, -1.7401e-01, 1.2351e-01, -4.3484e-02, 8.2056e-03, -7.9392e-04, 3.0664e-05),
    10: (-8.5851, -6.1832e-02, -1.8385e-02, 4.3053e-02, -1.8873e-02, 3.7664e-03, -3.6035e-04, 1.3257e-05),
    11: (1.6033, -1.0269e-01, 6.2634e-02, -2.2232e-02, 4.6774e-03, -5.8736e-04, 4.0579e-05, -1.1851e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488807B2/embodiment-5")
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
