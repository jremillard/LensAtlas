"""US9507126B2/embodiment-1: miniature camera lens, 6 elements, 4.32 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.32 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.329, None),  # 1: stop
    (2.663, 0.763, (1.544, 55.9)),
    (13.004, 0.054, None),
    (2.485, 0.24, (1.639, 23.5)),
    (1.572, 0.297, None),  # 5
    (3.425, 0.914, (1.544, 55.9)),
    (-5.759, 0.416, None),
    (-1.265, 0.3, (1.64, 23.3)),
    (-1.357, 0.03, None),
    (2.167, 0.35, (1.544, 55.9)),  # 10
    (1.989, 0.679, None),
    (4.272, 0.701, (1.53, 55.8)),
    (1.902, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.296, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.53043, 3.6435e-03, -2.6426e-02, 2.685e-02, -2.0212e-02, 6.6982e-03, -9.0366e-04, 0.0),
    3: (33.74, 2.9326e-02, -1.1488e-01, 8.6147e-02, -3.6068e-02, 8.5785e-03, -9.7086e-04, 0.0),
    4: (-31.105, 1.2237e-01, -3.5292e-01, 3.3899e-01, -1.747e-01, 5.1405e-02, -6.8829e-03, 0.0),
    5: (-10.749, 1.4643e-01, -3.3831e-01, 3.4396e-01, -2.0029e-01, 6.5817e-02, -9.0148e-03, 0.0),
    6: (-59.046, 1.2056e-01, -2.1079e-01, 1.9913e-01, -1.3447e-01, 4.8501e-02, -6.5029e-03, 0.0),
    7: (-90.0, -1.1771e-01, 9.3098e-02, -1.1988e-01, 9.6025e-02, -4.656e-02, 1.2717e-02, -1.5139e-03),
    8: (-1.0061, 1.5845e-01, -2.1896e-01, 1.9455e-01, -8.9587e-02, 2.0693e-02, -1.8289e-03, 0.0),
    9: (-11.199, -1.0562e-01, 3.4777e-02, 6.4581e-03, -7.7653e-04, -3.0383e-03, 8.4999e-04, 0.0),
    10: (-1.8324, 2.5449e-02, -1.1503e-01, 8.1751e-02, -3.9256e-02, 9.6513e-03, -9.4818e-04, 0.0),
    11: (-37.048, 1.4206e-01, -1.6189e-01, 8.4626e-02, -3.0721e-02, 6.5012e-03, -5.5321e-04, 0.0),
    12: (1.9061, -1.9411e-01, 7.1038e-02, -1.882e-02, -8.0841e-04, 1.8479e-03, -3.3802e-04, 1.5772e-05),
    13: (-0.90134, -1.6722e-01, 7.3886e-02, -2.6389e-02, 6.1865e-03, -8.7618e-04, 6.7581e-05, -2.173e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-1")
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
