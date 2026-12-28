"""US7660049B2/embodiment-1: miniature camera lens, 4 elements, 3.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.8 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.8713, 0.5, (1.53, 55.8)),  # 1
    (-100.0, 0.07, None),
    (INF, 0.531, None),  # 3: stop
    (1.95423, 1.7, (1.543, 60.3)),
    (-1.42028, 0.297, None),  # 5
    (-0.62629, 0.747, (1.583, 30.2)),
    (-2.63628, 0.143, None),
    (1.59982, 1.321, (1.53, 55.8)),
    (4.452, 0.2, None),
    (INF, 0.3, (1.517, 64.1)),  # 10
    (INF, 0.2, None),
    (INF, 0.46, (1.517, 64.1)),
    (INF, 0.534, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.00272, -6.10332e-02, 3.2304e-02, -5.13282e-02, 6.18713e-02, -1.37529e-02, -1.68608e-02),
    2: (-250.0, -1.09537e-01, 3.17358e-02, 3.30506e-02, -4.09328e-02, -5.30121e-05, 0.0),
    4: (-0.613815, -6.58492e-02, 2.83702e-02, -3.30825e-02, 8.67344e-03, -9.79206e-04, 0.0),
    5: (-0.506517, 4.28702e-02, -2.62576e-02, 3.00165e-03, 4.77652e-03, -1.34567e-03, 0.0),
    6: (-2.06646, 4.61575e-02, -2.32015e-02, -3.31102e-03, 1.34839e-02, -3.40218e-03, 0.0),
    7: (0.650119, 8.95925e-02, -1.26279e-03, -6.38942e-04, 6.42693e-04, -9.3118e-05, 0.0),
    8: (-6.75145, -2.31574e-02, -5.40945e-03, 6.21351e-04, 3.30465e-04, -1.03742e-04, 0.0),
    9: (2.81722, -1.28213e-02, -1.23486e-02, 3.4521e-03, -4.30096e-04, 1.54635e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7660049B2/embodiment-1")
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
