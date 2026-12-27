"""US7869142B2/embodiment-1: miniature camera lens, 4 elements, 4.91 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.91 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.122, None),  # 1: stop
    (2.01425, 0.721, (1.544, 55.9)),
    (-18.7648, 0.1, None),
    (-46.867, 0.55, (1.632, 23.4)),
    (4.6977, 0.937, None),  # 5
    (-2.09486, 0.556, (1.53, 55.8)),
    (-2.37611, 0.07, None),
    (1.8593, 0.972, (1.53, 55.8)),
    (1.57766, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.222, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.330366, 2.36612e-03, -7.9439e-03, 5.85432e-03, -1.46194e-02, 0.0, 0.0, 0.0),
    3: (0.0, -2.84867e-02, -6.21274e-02, 1.69169e-02, 4.86453e-03, 0.0, 0.0, 0.0),
    4: (0.0, -2.51581e-02, -8.36319e-02, 5.12692e-02, 7.42605e-03, 0.0, 0.0, 0.0),
    5: (-7.95134, 2.26805e-02, -4.03089e-02, 2.60131e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-23.2345, -1.8047e-02, -4.50186e-02, 1.94015e-02, -6.14233e-03, 5.50753e-04, -3.37428e-03, 1.18522e-03),
    7: (0.16311, -9.67362e-03, 4.17954e-04, 2.0695e-03, -8.06192e-04, 5.48087e-04, 2.20343e-04, -6.19409e-05),
    8: (-12.7549, -9.84532e-02, 1.43874e-02, 1.29109e-03, -2.841e-04, -2.05975e-05, -1.24354e-05, 2.76072e-06),
    9: (-6.11314, -5.41341e-02, 9.9304e-03, -1.57739e-03, 7.15239e-05, 8.24324e-06, -2.55392e-07, -1.35298e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7869142B2/embodiment-1")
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
