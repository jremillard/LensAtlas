"""US9864165B2/embodiment-2: miniature camera lens, 5 elements, 7.01 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.01 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.539, None),  # 1: stop
    (1.686, 0.902, (1.544, 55.9)),
    (33.669, 0.2, None),
    (25.778, 0.48, (1.65, 21.4)),
    (2.604, 0.82, None),  # 5
    (-150.369, 0.393, (1.65, 21.4)),
    (-7.076, 0.393, None),
    (-5.194, 0.3, (1.535, 55.7)),
    (77.399, 0.999, None),
    (-2.513, 0.566, (1.535, 55.7)),  # 10
    (-3.823, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.683, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.2429, 1.2327e-01, -6.7246e-02, 7.7497e-02, -7.2101e-02, 4.0658e-02, -8.8108e-03),
    3: (-35.69, -1.184e-01, 2.9326e-01, -4.2076e-01, 4.214e-01, -2.3188e-01, 4.9883e-02),
    4: (-90.0, -1.7225e-01, 5.1492e-01, -8.4676e-01, 9.4727e-01, -6.0545e-01, 1.5449e-01),
    5: (5.2455, -9.815e-02, 2.7713e-01, -3.1811e-01, 2.4628e-01, -1.4301e-01, 0.0),
    6: (-90.0, -6.1368e-02, 5.6028e-03, 1.6829e-01, -1.0807e-01, 1.8915e-02, 9.0578e-03),
    7: (-30.961, -1.1799e-01, 1.6919e-02, 8.2853e-02, 1.5261e-02, -1.9074e-02, 2.6262e-02),
    8: (6.4184, -9.9168e-02, -1.6075e-01, 2.5737e-01, -4.2337e-02, -6.6913e-02, 0.0),
    9: (-90.0, 3.7169e-03, -1.1982e-01, 2.0491e-01, -1.2241e-01, 3.1909e-02, -3.203e-03),
    10: (0.92207, -3.3735e-02, 3.4833e-02, -1.2486e-02, 9.8254e-03, -3.5615e-03, 4.538e-04),
    11: (1.4504, -7.1562e-02, 3.2972e-02, -1.0747e-02, 3.0557e-03, -4.9292e-04, 2.2307e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-2")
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
