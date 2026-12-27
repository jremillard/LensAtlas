"""US11237362B2/embodiment-10: wide-angle lens, 4 elements, 0.86 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.86 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.605, 0.236, (1.572, 57)),  # 1
    (1.116, 0.186, None),
    (INF, 0.075, None),  # 3: stop
    (4.501, 0.705, (1.572, 57)),
    (1.269, -0.032, None),  # 5
    (INF, 0.101, None),
    (0.448, 0.985, (1.572, 57)),
    (-0.386, -0.369, None),
    (INF, 0.454, None),
    (-0.253, 0.25, (1.707, 17.5)),  # 10
    (-0.503, 0.43, None),
    (INF, 0.11, (1.518, 64.2)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 2.9955e+00, -1.9646e+01, 1.6062e+02, -1.0906e+03, 5.423e+03, -1.8295e+04, 3.9207e+04, -4.7754e+04, 2.4955e+04),
    2: (6.0087, 4.9655e+00, 3.0586e+01, -1.4567e+03, 2.5579e+04, -1.1938e+05, -1.7116e+06, 2.4912e+07, -9.4473e+07, 3.3966e+07),
    4: (38.174, 5.9208e-01, 1.278e+01, -4.2587e+02, 1.0587e+04, -1.5943e+05, 1.4286e+06, -7.522e+06, 2.1594e+07, -2.6246e+07),
    5: (-0.23625, -9.5693e+00, 1.1031e+02, -1.1215e+03, 8.2828e+03, -4.2019e+04, 1.4208e+05, -3.0486e+05, 3.7472e+05, -2.0037e+05),
    7: (-6.7603, -3.0496e-01, 2.7104e+00, -2.0084e+01, 6.6826e+01, -5.0776e+01, -3.1044e+02, 9.85e+02, -1.15e+03, 4.9203e+02),
    8: (-5.6258, -3.3853e+00, 4.5137e+01, -3.7283e+02, 1.8404e+03, -5.6308e+03, 1.0822e+04, -1.2757e+04, 8.4524e+03, -2.414e+03),
    10: (-2.4997, -6.1615e-01, 1.8124e+01, -1.8449e+02, 1.0295e+03, -3.3771e+03, 6.6921e+03, -7.9069e+03, 5.1502e+03, -1.4287e+03),
    11: (-1.2558, 2.084e+00, -3.6037e+00, -5.9603e+00, 9.481e+01, -3.6854e+02, 7.2963e+02, -8.0531e+02, 4.7367e+02, -1.1621e+02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237362B2/embodiment-10")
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
