"""US9798105B2/embodiment-1: wide-angle lens, 4 elements, 0.75 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.75 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.04, 0.933, (1.544, 56)),  # 1
    (1.494, 0.6, None),
    (-52.992, 1.015, (1.66, 20.4)),
    (31.999, 0.05, None),
    (INF, 0.05, None),  # 5: stop
    (0.816, 0.756, (1.544, 56)),
    (-0.432, 0.05, None),
    (-1.307, 0.306, (1.634, 23.8)),
    (1.062, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.1, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.387, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-25.529, 2.8433e-02, -2.6804e-03, 7.1141e-05, 7.6065e-06),
    2: (-19.265, 1.0078e+00, -1.5933e+00, 2.1366e+00, 0.0),
    3: (50.0, -4.3301e-01, 6.3184e-01, -1.8349e+00, 2.1217e+00),
    4: (50.0, -1.5104e+00, 1.1791e+01, -8.8323e+01, 3.7243e+02),
    6: (-5.7204, -5.8782e-01, 4.4975e+00, -2.9208e+01, 0.0),
    7: (-1.9948, 9.7538e-01, -1.0856e+01, 3.1737e+01, -4.7385e+01),
    8: (1.3311, 2.3818e-01, -3.1403e+00, -8.7568e+00, 3.5807e+01),
    9: (-18.402, -5.6427e-01, 1.6136e+00, -3.9347e+00, 4.3086e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-1")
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
