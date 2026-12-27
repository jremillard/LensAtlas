"""US10466442B2/embodiment-6: telephoto lens, 4 elements, 3.2 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 550.0
STOP = 1
EPD = 3.2 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.015, None),  # 1: stop
    (INF, 0.22, (1.451, 67.8)),
    (INF, 0.015, None),
    (INF, 0.26, (1.508, 64.2)),
    (INF, 0.08, None),  # 5
    (1.057, 0.959, (1.508, 64.2)),
    (-0.899, 0.092, None),
    (-0.595, 0.25, (1.641, 19.5)),
    (1.899, 0.289, None),
    (0.447, 0.254, (1.641, 19.5)),  # 10
    (0.484, 1.225, None),
    (1.385, 0.467, (1.617, 23.5)),
    (27.778, 0.164, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.74337, 5.3645e-02, -1.9354e-02, 5.2018e-02, -1.6548e-02, -4.6194e-02),
    7: (-13.111, 3.8447e-01, -6.5176e-01, 1.9346e+00, -2.9764e+00, 1.4178e+00),
    8: (-7.9561, 8.3547e-01, -1.2477e+00, 2.4527e+00, -2.2312e+00, 3.9369e-01),
    9: (7.6241, -1.5941e-01, 3.7002e+00, -1.2923e+01, 2.5889e+01, -8.6761e+00),
    10: (-2.0558, -4.7383e-01, -3.0976e-01, -6.0844e+00, 2.1534e+01, -2.0674e+01),
    11: (-1.498, -9.1475e-01, -2.1505e+00, 7.116e+00, -7.1354e+00, 8.0075e-01),
    12: (1.7316, 5.656e-02, 2.935e-01, -8.2575e-01, 1.1798e+00, -4.9762e-01),
    13: (90.0, 2.3897e-01, 4.7576e-01, 8.5994e-01, -5.0063e+00, 9.7177e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-6")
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
