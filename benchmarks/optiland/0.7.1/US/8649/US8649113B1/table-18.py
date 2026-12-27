"""US8649113B1/table-18: miniature camera lens, 5 elements, 1.92 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.92 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.501, 0.222, (1.64, 23.3)),  # 1
    (1.156, 0.104, None),
    (INF, -0.054, None),  # 3: stop
    (0.937, 0.447, (1.542, 62.9)),
    (-5.02, 0.202, None),  # 5
    (-1.419, 0.222, (1.64, 23.3)),
    (-15.048, 0.053, None),
    (-3.658, 0.645, (1.544, 55.9)),
    (-0.539, 0.03, None),
    (1.857, 0.366, (1.535, 56.3)),  # 10
    (0.473, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.165, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.4556, 1.2126e-02, 4.0015e-01, -2.0946e+00, 3.4613e+00, -7.5684e-01, 0.0, 0.0),
    2: (-11.381, 2.949e-02, -5.7583e-01, 8.8588e+00, -4.571e+01, 9.9756e+01, 0.0, 0.0),
    4: (-6.2902, 7.4625e-02, 5.6077e-01, -3.13e+00, 3.9237e+00, 0.0, 0.0, 0.0),
    5: (2.7627, -5.9573e-01, -7.8982e-01, -2.5487e+00, 5.514e+00, 0.0, 0.0, 0.0),
    6: (-7.3732, -1.9015e+00, 2.3422e+00, -2.3528e+01, 1.0045e+02, -1.1523e+02, 0.0, 0.0),
    7: (3.0, -9.0697e-01, 9.1558e-01, -2.9475e-01, 0.0, 0.0, 0.0, 0.0),
    8: (9.4016, -7.9448e-02, -1.7171e+00, 8.1449e+00, -2.239e+01, 3.6842e+01, -3.8397e+01, 1.6931e+01),
    9: (-2.6399, -3.9853e-01, 3.7001e-03, 1.4023e+00, -2.1333e+00, 6.2356e-01, 3.7807e+00, -3.3487e+00),
    10: (-13.859, -9.1265e-01, 1.5858e+00, -1.8295e+00, 1.4891e+00, -7.8392e-01, 2.3349e-01, -3.0062e-02),
    11: (-3.988, -5.3884e-01, 8.7568e-01, -1.0188e+00, 7.5798e-01, -3.4947e-01, 8.9776e-02, -9.7537e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-18")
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
