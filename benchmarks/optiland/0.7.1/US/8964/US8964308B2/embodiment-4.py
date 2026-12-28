"""US8964308B2/embodiment-4: miniature camera lens, 5 elements, 3.46 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.46 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.131, 0.435, (1.544, 55.9)),  # 1
    (-4.05, -0.067, None),
    (INF, 0.296, None),  # 3: stop
    (4.406, 0.254, (1.634, 23.8)),
    (1.952, 0.211, None),  # 5
    (13.075, 0.599, (1.544, 55.9)),
    (-1.823, 0.406, None),
    (-0.633, 0.288, (1.633, 23.4)),
    (-0.964, 0.076, None),
    (1.646, 1.177, (1.535, 56.3)),  # 10
    (1.534, 0.5, None),
    (INF, 0.18, (1.517, 64.2)),
    (INF, 0.494, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-30.0, 1.542e-03, -5.7925e-02, -1.4345e-02, -8.3512e-02, 1.5159e-01, -1.2078e-01, 0.0),
    2: (-1.0, -3.4122e-02, -6.7764e-02, 8.5359e-02, -2.8137e-01, 3.4926e-01, -1.7695e-01, 0.0),
    4: (-28.609, -9.1422e-02, -1.2279e-01, 1.138e-01, 8.5734e-02, -4.3376e-01, 2.4326e-01, 0.0),
    5: (1.6525, -2.349e-01, 1.4059e-01, -4.2767e-01, 5.8599e-01, -4.9352e-01, 1.5163e-01, 0.0),
    6: (-30.0, -1.5187e-02, 1.4679e-02, 9.2641e-02, -8.2279e-02, 2.1675e-02, 1.1947e-03, 0.0),
    7: (-3.76, -2.2489e-02, -1.9257e-01, 3.3819e-01, -1.3593e-01, 1.505e-02, -6.3429e-04, 0.0),
    8: (-3.3698, 9.8059e-02, -9.8523e-01, 1.973e+00, -1.6158e+00, 6.2442e-01, -9.7833e-02, 0.0),
    9: (-6.2148, -2.227e-01, -4.1119e-02, 3.2252e-01, -1.9292e-01, 4.5836e-02, -4.2097e-03, 0.0),
    10: (-2.1619, -4.3219e-01, 2.7235e-01, -9.1262e-02, -8.0333e-03, 1.7727e-02, -4.9193e-03, 4.2567e-04),
    11: (-0.63091, -2.2773e-01, 1.0787e-01, -4.4056e-02, 1.2123e-02, -2.1565e-03, 2.1981e-04, -9.8844e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-4")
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
