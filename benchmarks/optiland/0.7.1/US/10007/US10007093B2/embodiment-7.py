"""US10007093B2/embodiment-7: wide-angle lens, 6 elements, 3.21 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.21 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-15.04, 1.768, (1.66, 20.4)),  # 1
    (-68.979, 0.647, None),
    (INF, -0.001, None),  # 3: stop
    (3.972, 0.25, (1.66, 20.4)),
    (4.104, 0.05, None),  # 5
    (8.408, 0.7, (1.535, 55.7)),
    (-4.808, 0.05, None),
    (8.366, 0.654, (1.544, 55.9)),
    (-6.007, 0.05, None),
    (4.385, 0.4, (1.56, 40)),  # 10
    (40.926, 1.282, None),
    (-1.997, 0.5, (1.66, 20.4)),
    (12.206, 0.2, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.277, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-50.0, 8.6096e-03, -4.4337e-04, 2.3782e-05, -1.4437e-08),
    2: (1.0, 4.9098e-02, -6.4282e-03, 2.0816e-03, 7.7149e-04),
    4: (8.8326, -3.1973e-02, -7.1784e-02, -4.4529e-02, -6.977e-03),
    5: (10.711, 6.2997e-02, -1.1763e-01, 2.553e-03, -4.5409e-03),
    6: (6.4746, 7.2906e-02, -6.736e-03, -4.6302e-02, 2.581e-02),
    7: (7.6046, -1.4876e-01, 1.4832e-02, -2.0816e-02, 2.8691e-02),
    8: (-23.322, -4.5935e-02, -4.9284e-02, 2.6563e-02, -3.1344e-03),
    9: (1.7046, -5.1987e-02, -2.1801e-02, -1.9916e-02, 8.8211e-03),
    10: (-46.255, -4.1109e-02, -9.1503e-02, 2.6367e-02, -3.592e-03),
    11: (-1.0, 1.4894e-02, -8.259e-02, 3.9301e-02, -7.0284e-03),
    12: (0.65443, -8.4257e-02, 3.9218e-03, -1.2453e-02, 3.862e-03),
    13: (-1.0, -4.234e-02, 2.9344e-03, 1.8921e-04, -1.9683e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007093B2/embodiment-7")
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
