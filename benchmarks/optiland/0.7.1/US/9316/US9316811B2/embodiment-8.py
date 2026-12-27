"""US9316811B2/embodiment-8: miniature camera lens, 6 elements, 2.86 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.152, None),  # 1: stop
    (1.575, 0.385, (1.544, 55.9)),
    (-8.872, 0.085, None),
    (-3.486, 0.23, (1.634, 23.8)),
    (-22.103, 0.419, None),  # 5
    (-49.567, 0.284, (1.634, 23.8)),
    (12.706, 0.214, None),
    (-3.343, 0.75, (1.544, 55.9)),
    (-0.702, 0.231, None),
    (-82.275, 0.23, (1.544, 55.9)),  # 10
    (0.851, 0.108, None),
    (2.591, 0.331, (1.614, 25.6)),
    (2.469, 0.36, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.23, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.7206, 1.6239e-01, -2.5585e-02, -3.2867e-01, 8.1576e-01, -1.0378e+00, 6.4538e-01, -1.8782e-01),
    3: (-27.249, 3.894e-02, 1.0705e-01, -8.374e-01, 2.2233e+00, -3.0022e+00, 1.8875e+00, -4.7943e-01),
    4: (-75.698, -5.7007e-02, 5.8275e-01, -2.0802e+00, 4.2624e+00, -4.9158e+00, 2.8855e+00, -6.3561e-01),
    5: (-1.0, 1.3079e-01, -4.0948e-01, 1.1604e+00, -2.3904e+00, 2.8601e+00, -1.8838e+00, 5.0695e-01),
    6: (-1.0, -1.7237e-01, -8.2379e-01, 3.2188e+00, -7.5506e+00, 1.0185e+01, -7.0956e+00, 1.9743e+00),
    7: (89.948, -6.4051e-02, -5.0532e-01, 1.2578e+00, -1.8871e+00, 1.9611e+00, -1.1645e+00, 2.9378e-01),
    8: (4.6978, 5.7434e-02, 1.0856e-01, -9.3685e-01, 1.7347e+00, -1.3661e+00, 4.9719e-01, -6.7591e-02),
    9: (-3.8217, -2.7109e-01, 3.6881e-01, -3.6595e-01, -2.2306e-02, 3.0745e-01, -1.8093e-01, 3.1331e-02),
    10: (-1.0, -2.8372e-01, 5.2253e-01, -6.2559e-01, 4.2495e-01, -1.5966e-01, 3.1159e-02, -2.4739e-03),
    11: (-6.736, -9.5289e-01, 1.6405e+00, -1.4066e+00, 6.437e-01, -1.6139e-01, 2.0908e-02, -1.0933e-03),
    12: (-0.30024, -5.0917e-01, 7.5366e-01, -6.1328e-01, 2.5553e-01, -5.5674e-02, 5.9893e-03, -2.49e-04),
    13: (-0.56415, 1.09e-01, -2.3635e-01, 1.5146e-01, -5.191e-02, 9.8357e-03, -9.5868e-04, 3.6925e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316811B2/embodiment-8")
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
