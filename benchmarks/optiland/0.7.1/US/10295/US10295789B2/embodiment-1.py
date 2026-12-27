"""US10295789B2/embodiment-1: miniature camera lens, 4 elements, 5.37 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.37 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.416, None),  # 1
    (INF, -0.416, None),  # 2: stop
    (1.547, 1.09, (1.535, 55.6)),
    (-99.879, 0.051, None),
    (71.179, 0.373, (1.65, 21.4)),  # 5
    (2.782, 1.404, None),
    (-11.182, 0.651, (1.65, 21.4)),
    (-3.721, 0.317, None),
    (-2.315, 0.297, (1.535, 55.6)),
    (-27.619, 0.458, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.2958, 4.1799e-02, 8.4701e-03, 2.027e-03, 1.2369e-03, -9.2869e-04, 1.5992e-03),
    4: (-243.04, 1.4609e-02, 1.6482e-02, 2.5537e-03, 2.1152e-02, 1.1433e-02, -1.2514e-03),
    5: (-480.61, 3.746e-03, 2.0168e-02, -8.867e-03, 2.2003e-02, 2.191e-02, -2.03e-02),
    6: (1.5181, 3.3652e-02, 1.1652e-02, 4.323e-02, -2.4195e-02, 1.2707e-02, 1.1073e-02),
    7: (62.834, -5.4134e-02, 3.0773e-02, -9.2026e-02, 6.1939e-02, -2.4585e-02, 2.2001e-03),
    8: (4.1682, -9.6327e-03, 4.4991e-02, -8.4343e-02, 5.2727e-02, -1.5837e-02, 1.9988e-03),
    9: (0.56459, -1.7025e-02, 4.8016e-02, -5.8307e-02, 3.8527e-02, -1.1103e-02, 1.2038e-03),
    10: (-320.04, -5.3268e-02, -1.0928e-03, 7.4362e-03, -2.5271e-03, 2.8425e-04, -7.5077e-06),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295789B2/embodiment-1")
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
