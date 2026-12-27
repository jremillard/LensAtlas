"""US11262545B2/embodiment-1: telephoto lens, 6 elements, 14.44 mm, f/3.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 14.44 / 3.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.85, None),  # 1
    (3.195, 2.1, (1.534, 55.9)),
    (32.92, 0.153, None),
    (9.758, 0.358, (1.603, 28.5)),
    (2.64, 0.111, None),  # 5
    (4.536, 0.98, (1.507, 70.5)),
    (44.039, 0.119, None),
    (INF, 0.135, None),  # 8: stop
    (18.901, 0.65, (1.559, 40.4)),
    (4.83, 0.562, None),  # 10
    (-6.408, 0.497, (1.669, 19.5)),
    (-4.065, 0.335, None),
    (-11.272, 0.3, (1.566, 37.4)),
    (80.984, 0.64, None),
    (INF, 5.0, (1.517, 64.2)),  # 15
    (INF, 2.586, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.53188, -9.6604e-04, -3.1751e-04, 5.5435e-05, -1.3662e-05, 8.5264e-07, 0.0, 0.0),
    3: (-74.29, 1.1076e-02, -2.8334e-03, 1.6634e-03, -5.3488e-04, 8.5104e-05, 0.0, 0.0),
    4: (24.608, -3.9567e-02, 1.913e-02, -7.8227e-03, 1.7144e-03, -1.859e-04, 0.0, 0.0),
    5: (1.0849, -6.2616e-02, 2.7676e-02, -1.3196e-02, 3.467e-03, -5.4201e-04, 0.0, 0.0),
    6: (0.0, 4.8597e-04, -1.6663e-04, 9.9594e-05, 3.6552e-05, 1.9341e-05, 0.0, 0.0),
    7: (0.0, -5.8478e-04, -2.9268e-04, 5.8847e-05, 1.0462e-05, 4.0491e-05, 0.0, 0.0),
    9: (-1.0, -5.0381e-03, 1.0616e-02, -9.4659e-04, -1.0483e-03, 1.7176e-04, 0.0, 0.0),
    10: (8.6917, -3.8097e-03, -2.1148e-03, 6.1215e-03, -3.0049e-03, -4.1248e-04, 0.0, 0.0),
    11: (15.869, 2.8832e-02, -5.5559e-02, 4.3359e-02, -1.907e-02, 3.659e-03, -1.5165e-04, 0.0),
    12: (-1.0, 4.1931e-02, -7.936e-02, 6.0985e-02, -2.5458e-02, 4.5678e-03, -1.0791e-04, 0.0),
    13: (15.052, -1.1723e-02, -7.4196e-02, 6.8926e-02, -2.9681e-02, 5.1464e-03, -3.8408e-04, 6.9239e-05),
    14: (-1.0, -4.4287e-02, -1.7083e-02, 1.803e-02, -4.2875e-03, -2.1643e-03, 1.1888e-03, -1.5832e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-1")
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
