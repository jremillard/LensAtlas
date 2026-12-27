"""US9042037B2/embodiment-3: miniature camera lens, 4 elements, 2.12 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.12 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.607, 0.313, (1.514, 56.8)),  # 1
    (-10.873, 0.006, None),
    (INF, 0.393, None),  # 3: stop
    (-2.41, 0.199, (1.639, 23.5)),
    (-2.284, 0.132, None),  # 5
    (-0.917, 0.668, (1.535, 55.7)),
    (-0.509, 0.171, None),
    (2.56, 0.406, (1.639, 23.5)),
    (0.619, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.7581, 2.8874e-02, -2.5243e-01, -1.2773e+00, 3.1596e+00, -5.1331e+00, -4.5347e+01, 1.2417e+02),
    2: (-55.473, -2.0885e-01, -8.4872e-01, 2.5367e+00, 1.1121e+00, 4.6315e+00, -1.1957e+03, 5.5104e+03),
    4: (-55.802, -3.7352e-01, -2.6271e+00, 1.9594e+00, 1.125e+01, -2.7588e+01, -3.3809e+01, 1.6487e+02),
    5: (-45.373, 6.068e-01, -2.2842e+00, 2.3233e+00, 1.9292e-01, -1.8469e+00, 5.1542e-01, -2.9473e-01),
    6: (-2.1204, 9.7085e-01, -6.4954e-01, 7.3817e-01, -4.8028e+00, 1.2065e+01, -1.239e+01, 4.466e+00),
    7: (-2.2446, -8.8459e-02, -1.0689e+00, 5.9149e+00, -1.6489e+01, 2.6949e+01, -2.1121e+01, 6.048e+00),
    8: (-9.9178, -6.9377e-02, -7.6667e-02, 1.3918e-01, -7.4212e-02, -7.1893e-03, 2.0924e-02, -5.6002e-03),
    9: (-5.7104, -9.186e-02, 2.9146e-02, 1.0254e-02, -1.6478e-02, 5.537e-03, -3.3228e-04, -9.5803e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9042037B2/embodiment-3")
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
