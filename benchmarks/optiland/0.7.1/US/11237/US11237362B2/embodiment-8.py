"""US11237362B2/embodiment-8: wide-angle lens, 4 elements, 0.95 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.95 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.415, 0.25, (1.545, 56.1)),  # 1
    (2.433, 0.186, None),
    (INF, 0.113, None),  # 3: stop
    (-3.532, 0.779, (1.544, 56)),
    (-0.924, -0.174, None),  # 5
    (INF, 0.204, None),
    (1.359, 0.95, (1.544, 56)),
    (-0.518, 0.07, None),
    (-0.363, 0.483, (1.669, 19.4)),
    (-0.728, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-57.248, 1.5088e+00, -2.6722e+00, 2.4024e+00, 5.9163e+00, -9.986e+00, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 2.8247e+00, 1.9419e+02, -8.3208e+03, 1.875e+05, -2.3932e+06, 1.7304e+07, -6.4545e+07, 9.4617e+07, 0.0),
    4: (0.0, 4.4956e-01, 1.2842e+01, -1.0549e+02, 2.7282e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.852e-01, 6.614e-01, 8.9218e+00, -3.9368e+01, 5.6575e+01, -2.5756e+01, 0.0, 0.0, 0.0),
    7: (-12.587, -2.6687e-02, 3.1015e+00, -2.2934e+01, 1.0063e+02, -2.6135e+02, 3.78e+02, -2.7555e+02, 7.5661e+01, 0.0),
    8: (-3.4013, -8.511e-01, -1.3524e+00, 3.1512e+01, -1.629e+02, 4.9335e+02, -9.5223e+02, 1.1207e+03, -7.1675e+02, 1.8836e+02),
    9: (-2.3332, -9.0789e-01, 5.7263e+00, -1.3653e+01, 2.0152e+01, -2.8182e+01, 2.6936e+01, 1.1454e+01, -4.1903e+01, 2.075e+01),
    10: (-0.83336, 9.85e-01, -2.0304e+00, 1.6233e+01, -6.6421e+01, 1.5441e+02, -2.1849e+02, 1.8516e+02, -8.5441e+01, 1.6239e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237362B2/embodiment-8")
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
