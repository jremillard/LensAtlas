"""US8724235B2/embodiment-3: miniature camera lens, 3 elements, 1.7 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.7 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.45559, 0.414, (1.544, 55.9)),  # 1
    (-1.46672, -0.038, None),
    (INF, 0.352, None),  # 3: stop
    (-0.36549, 0.25, (1.634, 23.8)),
    (-0.46465, 0.058, None),  # 5
    (1.68832, 0.519, (1.544, 55.9)),
    (1.23956, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-41.8865, 9.43122e-01, -9.6501e+00, 3.14117e+01, -7.45039e+01, 0.0),
    2: (0.0, -9.48167e-01, 1.13202e+00, -1.13477e+01, 4.20205e+01, 0.0),
    4: (-2.00315, -1.39775e+00, 1.39985e+01, 1.5048e+01, -1.57359e+02, 0.0),
    5: (-2.13661, -6.05446e-01, 6.49971e+00, 9.11346e+00, -3.77079e+01, 0.0),
    6: (-25.7014, -4.38448e-03, -7.67919e-02, 4.78071e-03, 0.0, 0.0),
    7: (-20.2952, -3.25462e-01, 5.37882e-01, -6.92228e-01, 4.27423e-01, -1.19507e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724235B2/embodiment-3")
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
