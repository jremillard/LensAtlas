"""US11860447B2/embodiment-4: camera lens, 5 elements, 10.5 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.5 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.256, None),  # 1: stop
    (2.903, 2.09, (1.545, 56.1)),
    (-13.22, 0.04, None),
    (11.569, 0.4, (1.669, 19.5)),
    (3.935, 2.777, None),  # 5
    (-9.162, 0.3, (1.544, 56)),
    (6.219, 0.002, None),
    (INF, 0.52, None),
    (-14.286, 0.309, (1.686, 18.4)),
    (127.861, 0.606, None),  # 10
    (-6.934, 0.996, (1.705, 17)),
    (-5.747, 0.331, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.40186, 1.3844e-04, 5.3994e-04, -2.2139e-04, 3.5761e-05, -5.4971e-07, -4.3147e-07, 1.4033e-08, 0.0, 0.0),
    3: (23.791, -9.8872e-03, 8.6828e-03, -2.4001e-03, 3.359e-04, -2.4298e-05, 7.8204e-07, 0.0, 0.0, 0.0),
    4: (-58.306, -2.3916e-02, 8.6894e-03, 3.1341e-04, -7.8355e-04, 1.676e-04, -1.1107e-05, 0.0, 0.0, 0.0),
    5: (-19.517, 2.1705e-02, -2.1483e-02, 1.7029e-02, -7.2813e-03, 1.7485e-03, -2.1644e-04, 1.0786e-05, 0.0, 0.0),
    6: (26.866, -2.1245e-02, -8.5721e-02, 1.233e-01, -1.1412e-01, 6.6576e-02, -2.2109e-02, 3.1494e-03, 0.0, 0.0),
    7: (-42.024, 3.3502e-03, -1.0303e-02, -4.9246e-02, 6.1019e-02, -2.9983e-02, 5.3082e-03, 0.0, 0.0, 0.0),
    9: (38.776, -1.7283e-01, 4.3857e-01, -6.9245e-01, 5.2827e-01, -2.0607e-01, 3.0033e-02, 3.5892e-03, -1.1262e-03, 0.0),
    10: (-59.0, -1.8102e-01, 4.1262e-01, -5.6637e-01, 4.2527e-01, -1.8978e-01, 5.0785e-02, -7.4947e-03, 4.6557e-04, 0.0),
    11: (-11.533, -8.5203e-02, 7.39e-02, -1.1976e-02, -2.8655e-02, 2.4575e-02, -9.2721e-03, 1.8819e-03, -1.997e-04, 8.7077e-06),
    12: (-0.083562, -1.3648e-01, 1.3691e-01, -1.2778e-01, 8.9307e-02, -4.1219e-02, 1.1949e-02, -2.0847e-03, 1.9953e-04, -8.0358e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11860447B2/embodiment-4")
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
