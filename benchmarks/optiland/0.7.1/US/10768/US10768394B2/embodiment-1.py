"""US10768394B2/embodiment-1: wide-angle lens, 3 elements, 1.2 mm, f/2.65. Optiland 0.7.1.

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
EPD = 1.2 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.072, None),  # 1: stop
    (-0.638, 0.18, (1.642, 36.9)),
    (-0.768, 0.02, None),
    (INF, 0.52, (1.535, 56)),
    (INF, 0.204, None),  # 5
    (1.353, 0.83, (1.535, 56)),
    (-0.593, 0.311, None),
    (-0.312, 0.527, (1.634, 20.4)),
    (-0.457, 0.3, None),
    (INF, 0.11, (1.508, 64.2)),  # 10
    (INF, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5934, 2.0576e+00, -1.9967e+01, 3.2911e+02, -2.3884e+03, 0.0, 0.0, 0.0),
    3: (0.63325, 2.0685e+00, -2.3657e+00, -1.3088e+01, 1.8912e+02, 0.0, 0.0, 0.0),
    4: (0.0, -9.5333e-01, -2.7144e+00, 3.9972e+00, -9.6471e+01, 6.555e+02, 0.0, 0.0),
    5: (0.0, -2.318e+00, 5.7458e+00, -2.698e+01, 9.2027e+01, -1.9147e+02, 1.6722e+02, 0.0),
    6: (-14.508, -6.7729e-01, 3.4758e-02, -4.5521e+00, 1.0236e+01, -3.3344e+00, -2.4191e+00, 0.0),
    7: (-0.94236, 7.8335e-01, -2.5546e+00, 4.0701e+00, -4.4452e+00, 3.0431e+00, -6.6135e-01, 0.0),
    8: (-2.091, -1.4826e-01, -5.1964e-01, 2.4971e+00, -3.1848e+00, 1.8624e+00, -4.3592e-01, 0.0),
    9: (-2.0867, 5.5292e-02, -3.3233e-01, 5.3272e-01, -3.1919e-01, -1.1253e-01, 2.2694e-01, -7.4784e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 6, 3: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-1")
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
