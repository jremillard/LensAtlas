"""US11079570B2/embodiment-6: miniature camera lens, 4 elements, 5.57 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 20000.0
STOP = 1
EPD = 5.57 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.775, None),  # 1: stop
    (1.662, 0.784, (1.61, 23.5)),
    (1.367, 0.054, None),
    (1.32, 0.537, (1.61, 23.5)),
    (3.859, 0.487, None),  # 5
    (INF, 0.718, None),
    (-1.307, 0.2, (1.633, 19.4)),
    (-1.383, 0.305, None),
    (-1.322, 0.28, (1.633, 19.4)),
    (-2.841, 0.5, None),  # 10
    (INF, 0.21, (1.504, 64.2)),
    (INF, 0.827, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.6344, 8.2353e-02, -2.2387e-04, -3.4019e-02, 2.8375e-02, -1.0305e-02, 1.3408e-03, 0.0),
    3: (-2.5173, -8.5493e-01, 1.3464e+00, -1.0267e+00, 4.202e-01, -8.9949e-02, 7.9818e-03, 0.0),
    4: (-0.73954, -9.3801e-01, 1.4141e+00, -1.0051e+00, 3.7213e-01, -6.85e-02, 4.9242e-03, 0.0),
    5: (2.428, -5.5044e-02, 1.4906e-01, -2.356e-02, -6.9999e-02, 3.7444e-02, -5.6053e-03, 0.0),
    7: (-3.103, 3.829e-01, 1.9577e-01, -3.0269e+00, 7.3493e+00, -1.0177e+01, 7.3762e+00, -2.0845e+00),
    8: (-3.859, 5.4146e-01, 2.5192e-01, -2.4223e+00, 3.9672e+00, -4.2152e+00, 2.665e+00, -6.7511e-01),
    9: (-90.0, -9.7866e-01, 6.1472e+00, -2.11e+01, 4.1615e+01, -4.7787e+01, 2.851e+01, -6.7227e+00),
    10: (-66.243, -1.4566e-02, 1.3471e-02, -1.2264e-01, -1.67e-02, 7.1633e-02, -2.9283e-02, 7.7486e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11079570B2/embodiment-6")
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
