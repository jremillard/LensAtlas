"""US9709776B2/embodiment-3: camera lens, 6 elements, 10.64 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.64 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.667, None),  # 1: stop
    (2.741, 1.639, (1.544, 55.9)),
    (21.578, 0.239, None),
    (20.669, 0.25, (1.639, 23.5)),
    (5.624, 0.706, None),  # 5
    (-76.923, 0.412, (1.639, 23.5)),
    (22.046, 0.134, None),
    (13.247, 2.2, (1.544, 55.9)),
    (25.73, 1.216, None),
    (19.706, 0.694, (1.544, 55.9)),  # 10
    (3.725, 0.202, None),
    (25.794, 1.764, (1.639, 23.5)),
    (-88.339, 0.493, None),
    (INF, 0.345, (1.517, 64.2)),
    (INF, 0.38, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.05895, 1.589e-03, -2.2361e-04, 4.3334e-04, -1.2374e-04, 2.2772e-05, 0.0, 0.0),
    3: (90.0, -5.2939e-03, -5.8308e-04, 6.3359e-03, -3.7756e-03, 1.0139e-03, -1.0486e-04, 0.0),
    4: (89.799, -2.3016e-02, 1.6315e-02, 3.7605e-03, -6.353e-03, 2.0591e-03, -2.4501e-04, 0.0),
    5: (-1.4641, -9.9006e-03, 2.2302e-02, -2.3288e-03, -1.4855e-03, 2.6942e-04, 0.0, 0.0),
    6: (90.0, -2.3023e-03, 5.529e-03, 4.0094e-03, -2.6329e-03, 6.3474e-04, -6.6888e-05, 0.0),
    7: (66.519, 3.0937e-04, 4.9138e-03, 2.1381e-03, -1.3898e-03, 3.5156e-04, -3.9688e-05, 0.0),
    8: (25.817, 6.5712e-04, 7.211e-04, 7.8495e-05, 0.0, 0.0, 0.0, 0.0),
    9: (-8.427, -2.5994e-04, 2.1448e-04, -4.2925e-05, 0.0, 0.0, 0.0, 0.0),
    10: (29.378, -3.2851e-02, -3.6064e-03, 2.462e-03, -4.0408e-04, 1.3844e-05, 2.6644e-06, -1.891e-07),
    11: (-0.40266, -4.0133e-02, 3.2e-03, 9.5742e-04, -3.1231e-04, 3.7562e-05, -2.1371e-06, 4.8404e-08),
    12: (58.552, -1.8095e-02, 7.6026e-03, -1.5094e-03, 1.5869e-04, -9.8999e-06, 3.5226e-07, -6.437e-09),
    13: (-90.0, -2.0123e-02, 6.2807e-03, -1.0107e-03, 9.1568e-05, -4.9274e-06, 1.4504e-07, -1.8303e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709776B2/embodiment-3")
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
