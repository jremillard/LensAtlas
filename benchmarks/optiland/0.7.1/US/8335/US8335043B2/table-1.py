"""US8335043B2/table-1: miniature camera lens, 5 elements, 6.16 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.16 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.875357, 1.328, (1.53, 55.8)),  # 1
    (1.265205, 1.932, None),
    (INF, 0.07, None),  # 3: stop
    (5.470139, 0.811, (1.53, 55.8)),
    (7194.67097, 0.07, None),  # 5
    (4.331176, 1.351, (1.64, 60.1)),
    (-4.392633, 0.1, None),
    (-11.686665, 0.507, (1.65, 21.4)),
    (5.209464, 0.68, None),
    (3.185043, 0.651, (1.53, 55.8)),  # 10
    (2.814553, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.769, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.03286, 4.54889e-02, -1.28042e-02, 1.05708e-03, -2.47035e-05),
    2: (-1.6095, 3.20471e-02, -1.86184e-02, 2.03593e-03, 5.6958e-05),
    4: (16.4298, -1.26675e-03, -1.35269e-02, 9.61447e-03, -5.57727e-03),
    5: (-1508970000.0, 2.94663e-03, 1.11736e-03, -6.99908e-05, 5.87777e-05),
    8: (36.7474, -3.4108e-02, -1.44674e-05, 2.04694e-03, -1.50537e-04),
    9: (-68.5832, -8.64489e-03, -3.52037e-03, 7.61484e-04, 3.41826e-05),
    10: (-87.3125, -5.08651e-02, 2.1741e-02, -3.59485e-03, 2.39369e-04),
    11: (-200.0, -7.06759e-02, 1.69818e-02, -2.67181e-04, -1.04383e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8335043B2/table-1")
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
