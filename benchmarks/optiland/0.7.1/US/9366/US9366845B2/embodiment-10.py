"""US9366845B2/embodiment-10: miniature camera lens, 7 elements, 4.31 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.31 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.017, 0.524, (1.571, 50.9)),  # 1
    (-65.317, 0.1, None),
    (5.011, 0.243, (1.535, 55.7)),
    (7.473, 0.052, None),
    (INF, 0.035, None),  # 5: stop
    (5.645, 0.24, (1.544, 55.9)),
    (3.025, 0.285, None),
    (3.931, 0.625, (1.535, 55.7)),
    (-7.163, 0.184, None),
    (-1.886, 0.685, (1.639, 23.5)),  # 10
    (-3.944, 0.16, None),
    (2.759, 0.939, (1.535, 55.7)),
    (5.668, 0.408, None),
    (3.098, 0.702, (1.535, 55.7)),
    (1.657, 0.55, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.44121, -2.7925e-03, -1.4523e-03, 8.9957e-03, -7.1935e-03, 2.81e-03, -5.6176e-04, 0.0),
    2: (-90.0, -6.0729e-02, 1.0296e-01, -8.706e-02, 4.2813e-02, -1.1746e-02, 1.3249e-03, 0.0),
    3: (-52.647, -8.3879e-02, 1.1013e-01, -1.175e-01, 5.1732e-02, 7.2692e-03, -6.2848e-03, 0.0),
    4: (-90.0, 2.3453e-02, -7.8608e-02, 7.6809e-02, -1.0782e-01, 6.5612e-02, 9.1499e-03, 0.0),
    6: (6.7438, 1.262e-02, -3.4785e-02, -4.5462e-02, -1.1942e-02, 4.4816e-02, -2.5794e-02, 0.0),
    7: (-18.282, -2.0792e-02, -2.9096e-02, -2.9052e-02, -5.7286e-03, -3.3949e-07, 0.0, 0.0),
    8: (-34.37, -3.0596e-03, -1.7556e-02, -1.0621e-02, -2.9892e-03, -3.9023e-03, 0.0, 0.0),
    9: (31.289, -7.6244e-02, 2.5788e-02, -2.5584e-02, -1.6928e-02, 1.9201e-02, -7.2368e-03, 1.1131e-03),
    10: (0.87442, -1.4822e-02, 6.8034e-02, -7.5044e-02, 4.4752e-02, -1.0306e-02, 1.0731e-03, 0.0),
    11: (-2.2726, -7.7815e-02, 8.1748e-02, -5.313e-02, 2.3619e-02, -5.3502e-03, 5.2246e-04, 0.0),
    12: (-16.732, -2.0969e-02, 1.0714e-02, -1.4568e-02, 5.1337e-03, -1.2721e-03, 1.4426e-04, 0.0),
    13: (-86.779, -2.5725e-03, 3.6469e-03, -4.7807e-03, 1.2153e-03, -1.1342e-04, 3.2593e-06, 0.0),
    14: (-2.4628, -1.797e-01, 5.5732e-02, -1.0371e-02, 1.4666e-03, -1.5039e-04, 9.3177e-06, -2.581e-07),
    15: (-1.4309, -1.3653e-01, 4.8495e-02, -1.3336e-02, 2.4665e-03, -2.7666e-04, 1.6751e-05, -4.1855e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-10")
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
