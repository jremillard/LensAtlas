"""US9348115B1/embodiment-2: miniature camera lens, 5 elements, 1.35 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.35 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-100.0, 0.5, (1.544, 55.9)),  # 1
    (1.939, 1.089, None),
    (-4.254, 2.936, (1.714, 38.9)),
    (-2.856, -0.05, None),
    (INF, 0.599, None),  # 5: stop
    (6.111, 1.226, (1.544, 55.9)),
    (-1.377, 0.501, None),
    (-1.099, 0.45, (1.65, 21.5)),
    (7.755, 0.075, None),
    (3.215, 1.184, (1.535, 55.7)),  # 10
    (-1.369, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.301, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (9.0, 3.9066e-03, -1.5529e-04, 2.1172e-07, 1.0659e-03, 0.0, 0.0),
    2: (-0.80589, -3.7492e-02, 2.0396e-02, -5.4135e-03, 2.9359e-03, 2.394e-05, -8.4204e-05),
    3: (0.36697, -3.4525e-02, 2.9064e-02, -1.3173e-02, 0.0, 0.0, 0.0),
    4: (7.1427, 8.0776e-02, 3.7931e-02, -1.4899e-01, 5.3167e-01, -7.3791e-01, 4.142e-01),
    6: (12.81, 3.1306e-02, -2.7695e-02, -9.2393e-03, 1.7239e-02, -4.655e-03, 0.0),
    7: (-0.39489, 9.1365e-02, -3.2997e-02, 6.4902e-03, -2.8234e-03, 3.0083e-03, 2.0561e-04),
    8: (-0.71228, 2.0801e-01, -6.1516e-02, -7.5331e-03, 9.2596e-03, -2.1497e-17, 0.0),
    9: (22.002, -3.3954e-02, 4.2078e-02, -1.4912e-02, 3.5871e-04, -1.9898e-17, 1.3979e-04),
    10: (-14.443, -2.5009e-02, 1.5052e-02, -6.844e-03, 5.5215e-03, -1.9265e-03, 0.0),
    11: (-4.1933, -4.7133e-02, 7.014e-02, -5.016e-02, 1.7069e-02, -2.3154e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348115B1/embodiment-2")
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
