"""US8395853B2/table-16: miniature camera lens, 5 elements, 2.94 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.94 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.049762, 0.326, (1.535, 56.3)),  # 1
    (1.010999, 1.06, None),
    (INF, 0.128, None),  # 3: stop
    (23.346058, 0.629, (1.633, 23.4)),
    (-4.812962, 0.07, None),  # 5
    (2.864002, 1.004, (1.678, 55.2)),
    (-1.882019, 0.117, None),
    (-1.688805, 0.398, (1.633, 23.4)),
    (5.116719, 0.696, None),
    (2.485744, 0.8, (1.53, 55.8)),  # 10
    (57.804779, 1.5, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.3, None),
    (INF, 0.4, (1.516, 64.1)),
    (INF, 0.459, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.206969, 3.91374e-03, -7.35595e-03, -2.543e-03, 1.11018e-03, 0.0),
    2: (-1.23829, 1.57716e-01, -8.54424e-03, 1.78758e-01, -2.57209e-01, 1.30021e-01),
    4: (0.0, 2.42298e-02, 2.38927e-02, -4.48059e-02, 2.81921e-02, 0.0),
    5: (-10.9684, -6.34729e-03, 3.75036e-03, 5.47458e-03, 2.91167e-03, 0.0),
    6: (-0.333613, 1.34847e-03, -1.74429e-04, -2.14729e-03, 0.0, 0.0),
    7: (-0.310628, -1.82845e-03, 4.09629e-03, -3.10081e-05, 2.32027e-04, 0.0),
    8: (-1.21806, 4.87072e-03, -5.55107e-04, 2.47541e-03, 9.81562e-04, 0.0),
    9: (5.34119, 1.3628e-03, 1.66484e-02, -1.53711e-03, 8.68611e-04, 0.0),
    10: (-4.97037, 2.74505e-02, -2.49321e-03, 6.00684e-04, -1.35884e-04, 0.0),
    11: (-1.0, 4.89116e-02, 2.06213e-03, -8.6964e-04, -1.06119e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8395853B2/table-16")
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
