"""US9671588B2/embodiment-6: miniature camera lens, 6 elements, 4.03 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.03 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7, 0.335, (1.544, 55.9)),  # 1
    (1.865, 0.303, None),
    (INF, -0.047, None),  # 3: stop
    (1.901, 0.534, (1.544, 55.9)),
    (-8.295, 0.05, None),  # 5
    (102.239, 0.265, (1.639, 23.5)),
    (2.492, 0.403, None),
    (4.782, 0.333, (1.639, 23.5)),
    (6.004, 0.314, None),
    (-3.233, 0.678, (1.544, 55.9)),  # 10
    (-0.866, 0.05, None),
    (-8.125, 0.611, (1.544, 55.9)),
    (1.199, 0.75, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.311, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.32057, -2.6126e-02, -6.0019e-03, -1.2882e-02, 6.7825e-03, -3.932e-03, 0.0),
    2: (-0.58285, -5.5272e-02, -3.1834e-02, 3.179e-03, 0.0, 0.0, 0.0),
    4: (-4.5187, 4.9583e-02, -4.9241e-02, -1.8385e-02, 1.646e-02, 0.0, 0.0),
    5: (-90.0, 9.0479e-02, -3.0985e-01, 3.301e-01, -1.3335e-01, 0.0, 0.0),
    6: (-90.0, 9.217e-02, -3.0386e-01, 3.9526e-01, -1.7932e-01, 5.2719e-03, 0.0),
    7: (2.9881, -2.3305e-02, -4.1487e-02, 6.9733e-02, -4.0368e-02, -1.1145e-03, 0.0),
    8: (11.94, -7.143e-02, -8.5848e-03, -1.5609e-02, -3.1221e-03, 4.7077e-04, 0.0),
    9: (-20.465, -5.6625e-02, 3.2675e-02, -5.625e-02, 3.9067e-02, -1.734e-02, 3.545e-03),
    10: (-1.6368, -1.077e-01, -1.3003e-02, 1.7688e-01, -1.3908e-01, 4.3536e-02, -5.1505e-03),
    11: (-2.5106, 2.4797e-02, -1.9988e-01, 2.7655e-01, -1.423e-01, 3.2856e-02, -2.8977e-03),
    12: (9.2904, -1.4956e-02, 3.9582e-02, -2.2307e-02, 5.6135e-03, -6.5853e-04, 3.0064e-05),
    13: (-8.8205, -5.4797e-02, 2.276e-02, -7.0516e-03, 1.2827e-03, -1.4239e-04, 7.2813e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671588B2/embodiment-6")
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
