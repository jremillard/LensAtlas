"""US10466442B2/embodiment-1: miniature camera lens, 4 elements, 3.18 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 1
EPD = 3.18 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.015, None),  # 1: stop
    (INF, 0.122, (1.451, 67.8)),
    (INF, 0.015, None),
    (INF, 0.223, (1.508, 64.2)),
    (INF, 0.08, None),  # 5
    (1.1, 0.696, (1.594, 26)),
    (-1.245, 0.093, None),
    (-0.558, 0.388, (1.634, 20.4)),
    (-39.375, 0.225, None),
    (0.476, 0.25, (1.626, 21.5)),  # 10
    (0.445, 1.178, None),
    (6.343, 0.5, (1.617, 23.5)),
    (-1.878, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.255, 8.389e-02, -1.1837e-01, 1.5791e-01, -4.3886e-01, 1.7287e-01),
    7: (-9.4133, 4.1217e-01, -1.8862e+00, 6.2597e+00, -8.3209e+00, 3.6144e+00),
    8: (-5.2864, 7.5428e-01, -1.7874e+00, 5.4005e+00, -6.0933e+00, 2.2067e+00),
    9: (-69.336, 8.661e-01, -9.984e-01, 4.0762e+00, -1.149e+01, 1.8711e+01),
    10: (-1.9982, -1.9367e-01, -9.0397e-01, -4.1163e+00, 1.0128e+01, -7.6227e+00),
    11: (-1.2984, -6.3328e-01, -1.2684e+00, -2.3361e+00, 1.7356e+01, -2.0594e+01),
    12: (-0.0668, 4.1909e-02, 2.1292e-01, -1.2023e-01, 8.3341e-02, 5.722e-02),
    13: (0.90338, 5.8638e-03, 4.0553e-01, -7.4961e-01, 1.0856e+00, -3.7741e-01),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-1")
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
