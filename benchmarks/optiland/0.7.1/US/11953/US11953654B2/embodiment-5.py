"""US11953654B2/embodiment-5: miniature camera lens, 4 elements, 2.57 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.57 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.08, 0.355, (1.544, 56)),
    (4.301, 0.121, None),
    (INF, 0.185, None),
    (-1.646, 0.22, (1.66, 20.4)),  # 5
    (-2.287, 0.348, None),
    (-2.877, 0.4, (1.544, 56)),
    (-0.747, 0.192, None),
    (6.804, 0.3, (1.544, 56)),
    (0.72, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.83779, 6.4438e-02, -3.2503e-01, 1.5519e+00, -4.8776e+00, 0.0, 0.0, 0.0),
    3: (-90.0, -7.2116e-03, -1.0667e+00, 1.4672e+00, -4.0314e+00, 0.0, 0.0, 0.0),
    5: (5.0821, -4.0461e-01, 1.1439e+00, -9.4649e+00, 4.299e+01, -4.7987e+01, 0.0, 0.0),
    6: (-3.2601, -2.3103e-01, -3.2333e-01, 3.7328e+00, -1.3783e+01, 3.9818e+01, -3.6232e+01, 0.0),
    7: (1.9266, 4.3412e-01, -1.6621e-01, -1.0939e+00, 1.7202e+00, -9.9177e-01, 2.0674e-01, -6.3497e-02),
    8: (-5.0378, 1.1497e-01, 1.0032e+00, -2.7614e+00, 3.1125e+00, -1.8077e+00, 5.3316e-01, 0.0),
    9: (-40.503, 8.2918e-03, -3.6237e-01, 4.3661e-01, -2.3241e-01, 6.5659e-02, -9.649e-03, 5.826e-04),
    10: (-5.873, -1.4808e-01, 4.9505e-02, -1.2317e-02, 1.2915e-03, 8.0173e-04, -3.3966e-04, 3.6891e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11953654B2/embodiment-5")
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
