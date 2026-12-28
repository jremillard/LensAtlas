"""US9176300B2/embodiment-1: wide-angle lens, 6 elements, 2 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.206, 0.5, (1.535, 56.3)),  # 1
    (1.634, 3.065, None),
    (-4.758, 2.419, (1.544, 55.9)),
    (-5.185, 0.22, None),
    (INF, -0.17, None),  # 5: stop
    (3.011, 1.693, (1.535, 56.3)),
    (-2.841, 0.311, None),
    (-10.819, 0.5, (1.634, 23.8)),
    (2.827, 0.05, None),
    (2.857, 2.0, (1.544, 55.9)),  # 10
    (-4.408, 0.1, None),
    (19.422, 0.4, (1.634, 23.8)),
    (4.227, 0.222, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.487, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.5054, 1.2262e-03, -7.4782e-06, -2.2015e-06, 1.2305e-07, 0.0, 0.0),
    2: (-0.93836, 5.0482e-03, 1.1988e-03, 1.5813e-04, -4.5758e-05, 0.0, 0.0),
    3: (1.08, -8.9748e-03, 9.6202e-04, 5.2464e-04, -6.3632e-05, 0.0, 0.0),
    4: (-88.634, -3.8627e-02, 4.9735e-02, -2.4176e-02, 7.4432e-03, 0.0, 0.0),
    6: (0.029764, 1.6367e-02, -2.3109e-02, 1.9132e-02, -9.309e-03, 0.0, 0.0),
    7: (2.2389, -5.0199e-02, 2.1608e-02, -2.7903e-03, -3.571e-04, 0.0, 0.0),
    8: (20.0, -8.557e-02, 4.9231e-03, 5.1587e-03, -4.7925e-03, 0.0, 0.0),
    9: (-7.0989, -2.1095e-02, 3.8109e-03, 6.9525e-03, -2.5276e-03, 0.0, 0.0),
    10: (-9.3761, -8.8326e-03, -1.4388e-03, 7.8752e-03, -2.1185e-03, 0.0, 0.0),
    11: (1.4607, -1.163e-01, 6.3772e-02, -1.9565e-02, 2.5856e-03, 0.0, 0.0),
    12: (-34.705, -1.9505e-01, 7.4061e-02, -1.5277e-02, 5.5118e-04, -8.6869e-06, 5.4417e-05),
    13: (0.61239, -9.6897e-02, 3.1665e-02, -6.8889e-03, 7.8804e-04, -3.668e-05, 5.8335e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176300B2/embodiment-1")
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
