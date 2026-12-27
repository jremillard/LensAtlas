"""US12352934B2/embodiment-4: telephoto lens, 2 elements, 3.14 mm, f/2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 4000.0
STOP = 1
EPD = 3.14 / 2.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.035, None),  # 1: stop
    (0.91112, 1.103, (1.683, 53.2)),
    (1.10917, 0.382, None),
    (-0.94479, 1.466, (1.673, 14)),
    (-0.92897, 0.548, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -8.24236e-03, -6.53451e-02, 2.64338e-01, -7.07505e-01, 5.9718e-01),
    3: (0.0, 3.96302e-01, -2.45275e+00, 4.90078e+01, -3.56605e+02, 1.00284e+03),
    4: (0.0, -7.8246e-01, -7.73276e+00, 9.36103e+01, -8.8854e+02, 2.4404e+03),
    5: (0.0, 1.21236e-01, -2.61321e-01, 1.30873e+00, -2.53919e+00, 2.12984e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12352934B2/embodiment-4")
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
