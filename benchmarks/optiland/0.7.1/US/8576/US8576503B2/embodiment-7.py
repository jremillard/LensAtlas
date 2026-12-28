"""US8576503B2/embodiment-7: miniature camera lens, 4 elements, 3.44 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.44 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.3006, 0.531, (1.535, 56.3)),  # 1
    (80.3213, 0.05, None),
    (INF, 0.101, None),  # 3: stop
    (-5.8432, 0.622, (1.634, 23.8)),
    (4.7105, 0.486, None),  # 5
    (-1.26317, 0.377, (1.543, 56.5)),
    (-3.1459, 0.06, None),
    (0.9527, 0.981, (1.53, 55.8)),
    (1.54938, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.426925, 5.55745e-02, 9.39548e-02, 1.61305e-02, -7.99044e-03, -5.46487e-06, 0.0),
    2: (47.0317, 1.213e-01, -2.87574e-01, 4.56422e-01, -4.70604e-01, -3.90501e-06, 0.0),
    4: (-1.0, 2.86512e-02, -4.74592e-01, 1.20302e+00, -2.75465e+00, -3.72229e-06, 0.0),
    5: (19.3452, 1.20609e-01, -5.15074e-01, 1.00134e+00, -1.25219e+00, 5.55177e-01, 0.0),
    6: (-20.0, -1.19805e-01, -1.99081e-01, 2.44442e-01, 5.7021e-03, -3.2358e-01, 0.0),
    7: (5.45672, -4.35941e-01, 4.90531e-01, -3.12017e-01, 7.97899e-02, 3.36807e-02, 0.0),
    8: (-7.86042, -2.22047e-01, 1.36854e-01, -3.65796e-02, 3.92287e-03, 1.67532e-04, -5.55869e-05),
    9: (-1.76361, -1.88592e-01, 8.31198e-02, -2.74184e-02, 5.24711e-03, -4.35283e-04, 6.44836e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576503B2/embodiment-7")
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
