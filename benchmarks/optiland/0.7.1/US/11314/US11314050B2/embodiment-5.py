"""US11314050B2/embodiment-5: miniature camera lens, 8 elements, 5.18 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.18 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.543, None),  # 1: stop
    (3.682, 0.804, (1.545, 56.1)),
    (-122.745, 0.035, None),
    (2.901, 0.32, (1.669, 19.5)),
    (2.124, 0.477, None),  # 5
    (INF, -0.111, None),
    (6.193, 0.367, (1.544, 56)),
    (7.343, 0.115, None),
    (INF, 0.195, None),
    (7.026, 0.35, (1.669, 19.5)),  # 10
    (5.164, 0.097, None),
    (18.4, 1.1, (1.544, 56)),
    (-4.152, 0.108, None),
    (-1.834, 0.42, (1.584, 28.2)),
    (-3.017, 0.035, None),  # 15
    (1.949, 0.614, (1.544, 56)),
    (4.293, 0.673, None),
    (3.739, 0.5, (1.534, 55.9)),
    (1.725, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.38301, 3.3457e-03, 5.3209e-04, 5.5213e-05, -4.2169e-04, 2.8564e-04, -6.9022e-05, 6.125e-06, 0.0, 0.0),
    3: (0.0, 3.108e-02, -4.0668e-02, 3.1959e-02, -1.5322e-02, 4.5562e-03, -7.7228e-04, 5.6791e-05, 0.0, 0.0),
    4: (0.0, -1.1795e-02, -2.8434e-02, 8.4738e-03, 4.2272e-03, -3.9783e-03, 1.0982e-03, -1.0458e-04, 0.0, 0.0),
    5: (0.0, -4.7194e-02, 3.9451e-03, -2.7541e-02, 2.6183e-02, -1.3431e-02, 3.6485e-03, -3.9543e-04, 0.0, 0.0),
    7: (-12.701, -9.3118e-03, 1.4574e-02, -2.103e-02, 8.5561e-03, -9.1632e-04, 1.3193e-05, 0.0, 0.0, 0.0),
    8: (-9.9618, -3.2069e-02, 8.7149e-03, 3.4697e-03, -1.9207e-02, 1.7476e-02, -6.0516e-03, 7.4493e-04, 0.0, 0.0),
    10: (12.423, -6.7989e-02, 1.6834e-02, -6.9501e-03, -1.7436e-02, 1.9061e-02, -7.0389e-03, 8.6756e-04, 0.0, 0.0),
    11: (0.13203, -6.6548e-02, 2.7006e-02, 1.2512e-02, -3.876e-02, 2.8809e-02, -1.0334e-02, 1.8573e-03, -1.3525e-04, 0.0),
    12: (88.6, -4.5475e-02, 1.6774e-02, 1.7014e-02, -2.3155e-02, 7.1384e-03, 1.3147e-03, -1.2739e-03, 2.846e-04, -2.2209e-05),
    13: (-0.88185, -2.8815e-02, -3.8965e-02, 3.4192e-02, -5.4432e-04, -1.1288e-02, 6.5272e-03, -1.7663e-03, 2.4374e-04, -1.371e-05),
    14: (-0.96984, 9.9388e-02, -1.1724e-01, 9.7748e-02, -4.9187e-02, 1.6068e-02, -3.3711e-03, 4.295e-04, -2.9663e-05, 8.3048e-07),
    15: (-0.80226, 9.8134e-04, -1.5649e-02, 2.2429e-02, -1.5236e-02, 6.071e-03, -1.3937e-03, 1.8129e-04, -1.2446e-05, 3.5052e-07),
    16: (-1.0014, -3.5806e-02, -1.2874e-03, -5.6061e-03, 4.6488e-03, -1.7886e-03, 3.7546e-04, -4.3285e-05, 2.5712e-06, -6.1554e-08),
    17: (-0.75632, 8.9864e-02, -8.4239e-02, 3.5938e-02, -1.0054e-02, 1.859e-03, -2.203e-04, 1.5989e-05, -6.4628e-07, 1.1144e-08),
    18: (-2.6306, -1.0128e-01, 1.1717e-02, 2.5804e-03, -8.5251e-04, 1.0234e-04, -6.2547e-06, 1.7796e-07, -7.1276e-10, -4.7919e-11),
    19: (-0.924, -1.384e-01, 4.1232e-02, -1.0109e-02, 1.8994e-03, -2.4794e-04, 2.1003e-05, -1.0886e-06, 3.1204e-08, -3.779e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-5")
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
