"""US9488808B1/embodiment-1: miniature camera lens, 6 elements, 6.44 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.44 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.679, 0.753, (1.544, 55.9)),  # 1
    (-59.361, 0.012, None),
    (INF, 0.043, None),  # 3: stop
    (60.1, 0.286, (1.639, 23.5)),
    (3.84, 0.263, None),  # 5
    (11.846, 0.479, (1.639, 23.5)),
    (10.138, 0.134, None),
    (23.471, 0.388, (1.544, 55.9)),
    (3.939, 0.352, None),
    (6.639, 0.406, (1.639, 23.5)),  # 10
    (15.355, 1.559, None),
    (-2.708, 0.488, (1.544, 55.9)),
    (-6.493, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.411, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.9905, 1.4747e-01, -9.0801e-02, 6.4144e-02, -3.2126e-02, 5.2415e-03, -4.9261e-04, 0.0),
    2: (-90.0, -1.1657e-01, 3.4557e-01, -5.1313e-01, 4.032e-01, -1.6726e-01, 2.8815e-02, 0.0),
    4: (23.396, -1.5617e-01, 5.3312e-01, -7.6102e-01, 6.147e-01, -2.5561e-01, 4.2637e-02, 0.0),
    5: (7.863, -1.2885e-01, 3.5786e-01, -3.7793e-01, 2.3337e-01, 1.0249e-01, -1.3265e-01, 0.0),
    6: (-24.799, -1.2991e-01, 2.0201e-01, -1.9648e-02, 1.4381e-02, -1.204e-03, -2.1851e-02, 0.0),
    7: (86.927, -1.8543e-01, 3.2571e-01, -1.5259e-01, -6.2244e-02, 2.3679e-01, -1.3582e-01, 0.0),
    8: (84.052, -2.0076e-01, 4.815e-01, -5.57e-01, 2.788e-01, 3.5831e-02, -5.0224e-02, 0.0),
    9: (-7.9854, -1.171e-01, 4.0987e-01, -5.5591e-01, 4.03e-01, -1.5234e-01, 2.5138e-02, 0.0),
    10: (-5.2127, -1.6121e-01, 1.7628e-01, -9.5116e-02, 2.6181e-02, -3.1053e-03, -3.5228e-04, 0.0),
    11: (28.673, -9.8368e-02, 9.382e-02, -5.6034e-02, 3.3588e-02, -1.5119e-02, 3.528e-03, -3.3686e-04),
    12: (0.16311, -1.0454e-01, 1.0696e-01, -6.121e-02, 1.9174e-02, -2.9574e-03, 1.9326e-04, -2.4189e-06),
    13: (-15.781, -1.2563e-01, 9.071e-02, -4.051e-02, 9.7461e-03, -1.1985e-03, 4.734e-05, 2.2159e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488808B1/embodiment-1")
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
