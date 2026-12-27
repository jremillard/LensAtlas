"""US8542448B2/table-15: miniature camera lens, 5 elements, 3.53 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.53 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (2.2947, 0.5789, (1.53339, 55.9)),
    (-6.9045, 0.1, None),
    (7.3628, 0.4, (1.63351, 23.6)),
    (2.0143, 0.3224, None),  # 5
    (3.4106, 0.4701, (1.53339, 55.9)),
    (6.2565, 0.4731, None),
    (-6.7626, 0.7385, (1.53339, 55.9)),
    (-1.1131, 0.1, None),
    (1.4164, 0.401, (1.53339, 55.9)),  # 10
    (0.6084, 0.6, None),
    (INF, 0.145, (1.51633, 64.1)),
    (INF, 0.4485, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (1.5548927, -2.6414855e-02, 1.5433541e-01, -7.0735809e-01, 9.7539518e-01, 4.5496631e-01, -3.0386546e+00, 3.284629e+00, -1.1975096e+00),
    2: (1.7767865, -2.4416632e-02, 1.4819985e-01, -7.0869942e-01, 9.6978791e-01, 4.5378014e-01, -3.0401584e+00, 3.2907514e+00, -1.2077217e+00),
    3: (0.0, 4.2259936e-02, -4.5590664e-01, 1.1424874e+00, -1.9195059e+00, 2.6129863e+00, -2.8010698e+00, 1.7586789e+00, -4.6641827e-01),
    4: (0.0, 4.8640823e-02, -5.2372723e-01, 1.1964125e+00, -2.0659644e+00, 3.6122435e+00, -4.4636475e+00, 2.8853499e+00, -7.1994537e-01),
    5: (0.33201597, 4.1620049e-02, -4.2317888e-01, 6.7134825e-01, -6.2882988e-01, 7.4636505e-01, -8.4681472e-01, 4.9943061e-01, -1.0846272e-01),
    6: (-16.228059, -2.1694421e-02, 3.3506855e-02, -4.1476716e-01, 4.6651331e-01, 4.2448317e-01, -1.2744424e+00, 9.8863773e-01, -2.6570121e-01),
    7: (-195.41364, -3.4636732e-02, 2.2437631e-01, -5.963087e-01, 3.5378419e-01, 3.1216621e-01, -5.5526237e-01, 2.7948051e-01, -4.8961164e-02),
    8: (15.225957, -6.2595305e-02, 4.0473408e-01, -7.1500493e-01, 3.9175344e-01, 1.0380391e-01, -2.6330992e-01, 1.5618964e-01, -3.9074913e-02),
    9: (-10.933329, -3.5675108e-01, 2.8223257e-01, -2.9135928e-02, -1.1178005e-01, -9.9943738e-03, 7.2134926e-02, -1.7382724e-02, -2.3404937e-03),
    10: (-5.7980917, -2.0897724e-01, -8.7158858e-02, 1.044119e-01, -1.8989809e-02, 1.1241069e-02, -1.1319415e-02, 3.7447363e-03, -4.1018767e-04),
    11: (-3.7745367, 2.7128062e-02, -3.0219734e-01, 2.658747e-01, -4.6243798e-02, -6.5120647e-02, 4.595456e-02, -1.2109069e-02, 1.1851884e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8542448B2/table-15")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
