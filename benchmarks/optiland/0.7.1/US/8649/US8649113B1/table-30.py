"""US8649113B1/table-30: miniature camera lens, 5 elements, 3.04 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.04 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (2.172, 0.23, (1.544, 55.9)),
    (1.574, 0.05, None),
    (1.527, 0.644, (1.544, 55.9)),
    (-10.421, 0.256, None),  # 5
    (INF, 0.305, (1.634, 23.8)),
    (4.154, 0.344, None),
    (-2.372, 0.714, (1.544, 55.9)),
    (-0.757, 0.05, None),
    (3.45, 0.589, (1.535, 56.3)),  # 10
    (0.76, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-21.507, 1.2869e-01, -4.2342e-01, 6.6151e-01, -8.1372e-01, 3.9825e-01, -3.2414e-02),
    3: (-2.1945, -3.042e-01, 2.3683e-01, -6.1435e-01, 6.7602e-01, -3.1277e-01, 1.1884e-01),
    4: (-3.9639, -9.5988e-02, 1.4597e-02, 1.8631e-02, -6.431e-01, 9.2599e-01, -3.3914e-01),
    5: (50.0, -1.6547e-01, -7.9649e-02, 1.924e-01, -6.0812e-01, 6.3074e-01, -2.1735e-01),
    6: (-1.0, -4.0087e-01, -5.5343e-02, -1.7538e-01, 6.6666e-01, -3.5774e-01, 0.0),
    7: (-41.459, -1.0923e-01, -8.4051e-02, 1.6376e-01, -5.2108e-02, -9.3755e-03, 0.0),
    8: (0.27399, 7.6372e-02, 7.2151e-02, -2.6194e-01, 2.6011e-01, -1.1086e-01, 1.4421e-02),
    9: (-3.304, -2.1082e-01, 2.188e-01, -1.7326e-01, 6.7265e-02, 7.2355e-03, -5.4683e-03),
    10: (-10.696, -9.431e-02, 7.3439e-03, 7.0656e-03, -1.5038e-03, -1.2099e-04, 4.0787e-05),
    11: (-4.7645, -7.1577e-02, 2.5892e-02, -7.7141e-03, 1.3259e-03, -1.1852e-04, 3.7385e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-30")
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
