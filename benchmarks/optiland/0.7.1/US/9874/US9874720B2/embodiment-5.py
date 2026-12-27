"""US9874720B2/embodiment-5: miniature camera lens, 5 elements, 4.19 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.19 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.409, None),  # 1: stop
    (1.422, 0.628, (1.544, 55.9)),
    (12.785, 0.042, None),
    (65.061, 0.23, (1.639, 23.5)),
    (3.932, 0.347, None),  # 5
    (-19.301, 0.402, (1.639, 23.5)),
    (-19.735, 0.474, None),
    (3.2, 0.301, (1.639, 23.5)),
    (2.717, 0.434, None),
    (2.082, 0.713, (1.535, 55.7)),  # 10
    (1.556, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.341, 1.7063e-01, -1.6929e-03, -1.7319e-01, 2.6395e-01, -1.3905e-01, 0.0, 0.0),
    3: (89.901, -2.0149e-01, 3.8437e-01, -3.2421e-01, 9.8898e-02, -1.7931e-02, 0.0, 0.0),
    4: (-20.38, -2.2908e-01, 6.3941e-01, -6.774e-01, 3.7293e-01, -6.592e-02, 0.0, 0.0),
    5: (-32.967, -6.5327e-03, 2.7135e-01, -2.2748e-01, -3.1428e-02, 2.142e-01, 0.0, 0.0),
    6: (34.515, -1.5939e-01, 6.4187e-02, -1.8357e-01, 4.5398e-01, -5.2698e-01, 2.9575e-01, 0.0),
    7: (53.708, -1.4997e-01, 1.0273e-01, -2.0582e-01, 3.6118e-01, -3.0273e-01, 1.2149e-01, 0.0),
    8: (-90.0, 3.1097e-02, -1.7291e-01, 9.7627e-02, -2.8834e-02, -1.4635e-02, 8.2738e-03, 0.0),
    9: (-89.881, 6.1132e-04, -7.3771e-02, 4.5126e-02, -2.2341e-02, 7.3166e-03, -8.2201e-04, -4.7331e-05),
    10: (-24.765, -1.5404e-01, 3.4391e-02, 5.9047e-03, -3.2867e-03, 4.5032e-04, -1.7484e-05, -4.5361e-07),
    11: (-7.6073, -9.8884e-02, 4.2029e-02, -1.7838e-02, 5.2802e-03, -9.5575e-04, 9.3717e-05, -3.7484e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-5")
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
