"""US10241299B2/embodiment-4: miniature camera lens, 4 elements, 1.324 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.324 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.826378369, 0.242, (1.545, 55.96)),  # 1
    (2.059435851, 0.047, None),
    (INF, 0.054, None),  # 3: stop
    (1.54316432, 0.202, (1.642, 22.46)),
    (1.399177166, 0.106, None),  # 5
    (-1.190735147, 0.318, (1.545, 55.96)),
    (-0.35305323, 0.029, None),
    (0.839506984, 0.178, (1.642, 22.46)),
    (0.333323218, 0.137, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.567331, 1.655126e-01, -5.824348e-01, -1.182978e+01, 2.172763e+02, -1.738758e+03, -6.889623e+01, 3.431766e+04, 0.0, 0.0),
    2: (19.7085, -1.704701e+00, -1.972977e+00, -4.312127e+01, 8.464405e+02, -5.534995e+03, -1.786065e+03, 1.251304e+05, 0.0, 0.0),
    4: (-3.621785, -2.312997e+00, -6.927249e-01, -1.072428e+02, -8.996457e+01, 1.529361e+04, -1.154865e+05, 3.273054e+05, 0.0, 0.0),
    5: (2.839174, -6.249596e-01, -8.604247e+00, 6.598151e+01, -7.998883e+02, 5.797895e+03, -2.122366e+04, 3.343841e+04, 0.0, 0.0),
    6: (-24.9783, 2.870682e-01, -1.986057e+00, -2.11358e+01, 1.115432e+03, -7.270311e+03, -3.285153e+03, 1.858558e+05, -6.862888e+05, 9.040614e+05),
    7: (-1.149578, 3.210857e+00, -6.019237e+01, 1.049823e+03, -1.157197e+04, 7.80789e+04, -3.109808e+05, 7.126193e+05, -8.533113e+05, 3.811336e+05),
    8: (-10.33119, -7.386775e+00, 6.697799e+01, -4.248551e+02, 1.485653e+03, -1.508217e+03, -8.709124e+03, 3.811917e+04, -6.206508e+04, 3.804853e+04),
    9: (-5.062763, -4.681364e+00, 3.876766e+01, -2.405526e+02, 9.983928e+02, -2.753831e+03, 4.961749e+03, -5.593459e+03, 3.571264e+03, -9.839921e+02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241299B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
