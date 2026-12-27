"""US10578838B2/embodiment-12: miniature camera lens, 5 elements, 5.11 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.11 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.412, None),  # 1: stop
    (1.321, 0.562, (1.545, 56.1)),
    (11.899, 0.085, None),
    (-14.128, 0.2, (1.66, 20.4)),
    (3.135, 0.209, None),  # 5
    (INF, 0.142, None),
    (3.888, 0.407, (1.66, 20.4)),
    (13.231, 0.373, None),
    (-5.362, 0.3, (1.614, 26)),
    (-7.494, 1.221, None),  # 10
    (-2.872, 0.446, (1.544, 56)),
    (24.936, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.365, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.21687, 7.4088e-03, 4.2689e-02, -4.5218e-02, 1.7279e-02, 2.6921e-02, 0.0, 0.0),
    3: (68.382, 4.7559e-03, 2.8093e-01, -1.0123e+00, 1.6317e+00, -9.1118e-01, 0.0, 0.0),
    4: (90.0, 7.8797e-02, 2.4937e-01, -1.1712e+00, 2.382e+00, -2.0148e+00, 4.8872e-01, 0.0),
    5: (-3.2484, 7.9183e-02, 3.1472e-01, -1.4489e+00, 3.9411e+00, -4.7575e+00, 2.1749e+00, 0.0),
    7: (-8.3955, -6.0537e-02, -9.4476e-02, 4.9438e-01, -1.0517e+00, 1.285e+00, -5.3574e-01, 0.0),
    8: (51.294, -1.5193e-01, 9.0377e-02, -6.7059e-01, 1.6594e+00, -1.8805e+00, 9.1213e-01, 0.0),
    9: (21.818, -1.7798e-01, 1.7024e-01, -7.9085e-01, 6.5856e-01, 5.8297e-01, -1.1405e+00, 4.6947e-01),
    10: (17.116, -5.3732e-02, 1.7076e-01, -5.5806e-01, 8.7736e-01, -6.5906e-01, 2.3869e-01, -3.393e-02),
    11: (-25.623, -2.5014e-01, 2.4915e-01, -1.808e-01, 8.2231e-02, -2.1203e-02, 2.8581e-03, -1.5762e-04),
    12: (-99.0, -1.4117e-01, 9.7232e-02, -5.1349e-02, 1.6825e-02, -3.3623e-03, 3.7994e-04, -1.8571e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10578838B2/embodiment-12")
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
