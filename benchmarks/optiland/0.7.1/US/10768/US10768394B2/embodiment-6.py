"""US10768394B2/embodiment-6: miniature camera lens, 4 elements, 1.98 mm, f/2.65. Optiland 0.7.1.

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
EPD = 1.98 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-0.761, 0.188, (1.536, 56.1)),  # 1
    (-0.808, -0.098, None),
    (INF, 0.292, None),  # 3: stop
    (1.295, 0.379, (1.535, 56)),
    (1.722, 0.845, None),  # 5
    (-205.339, 0.854, (1.535, 56)),
    (-0.678, 0.53, None),
    (-0.422, 0.636, (1.641, 19.5)),
    (-0.585, 0.2, None),
    (INF, 0.21, (1.508, 64.2)),  # 10
    (INF, 0.164, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.99617, 4.0368e-01, -4.1534e+00, 1.8467e+01, -3.8675e+01, 0.0, 0.0, 0.0),
    2: (1.54, 4.7145e-01, 3.9394e-01, 1.3699e+00, 3.3852e+01, 0.0, 0.0, 0.0),
    4: (-0.79376, -8.3974e-01, 1.1862e+00, -8.1308e+00, 3.0162e+01, -4.1773e+01, 0.0, 0.0),
    5: (-0.32271, -7.6711e-01, 1.0603e+00, -7.5189e+00, 2.653e+01, -4.3925e+01, 2.6208e+01, 0.0),
    6: (-99.0, -1.4974e-01, -7.8681e-01, 2.401e+00, -4.5235e+00, 3.7649e+00, -9.5684e-01, 0.0),
    7: (-1.1029, 3.3158e-01, -8.7435e-01, 1.1076e+00, -5.5435e-01, -2.4296e-01, 2.6674e-01, 0.0),
    8: (-2.4038, 1.9315e-01, -1.0786e+00, 2.5757e+00, -2.8155e+00, 1.4601e+00, -2.9147e-01, 0.0),
    9: (-2.2404, 2.8737e-01, -7.5416e-01, 6.7568e-01, -2.5164e-02, -3.4224e-01, 2.0577e-01, -3.7666e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-6")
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
