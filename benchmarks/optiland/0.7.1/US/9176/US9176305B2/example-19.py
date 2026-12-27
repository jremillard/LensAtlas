"""US9176305B2/example-19: camera lens, 6 elements, 4.21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.8779, 1.75, (1.713, 53.9)),  # 1
    (3.3964, 1.5, None),
    (9.4875, 2.5, (1.755, 52.3)),
    (-19.1241, 0.95, None),
    (33.9076, 0.8, (1.61396, 25.5)),  # 5
    (4.813, 0.25, None),
    (INF, 0.25, None),  # 7: stop
    (76.0495, 2.9, (1.58313, 59.4)),
    (-4.2338, 0.15, None),
    (4.4704, 3.0, (1.53389, 56)),  # 10
    (-6.5586, 1.0, None),
    (-4.5889, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.078, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, 3.1393128e-02, -8.6960673e-02, 9.1434536e-02, -5.9009652e-02, 1.9953415e-02, -2.7353426e-03),
    6: (-1.0, 6.519193e-03, -1.9952509e-02, 5.2779971e-03, 2.185822e-03, -1.8920639e-03, 4.1913551e-04),
    10: (-1.0, -1.3732364e-03, 2.8895238e-03, -1.3324877e-03, 6.8770942e-04, -1.6582422e-04, 2.0886941e-05),
    11: (-1.0, 8.3254704e-03, -8.4463389e-03, 4.9965045e-03, -1.6934405e-03, 3.4607803e-04, -2.8861121e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-19")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
