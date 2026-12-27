"""US11340430B2/embodiment-8: wide-angle lens, 9 elements, 1.84 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.84 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-9.737, 0.3, (1.544, 56)),  # 1
    (1.606, 0.877, None),
    (INF, -0.404, None),
    (1.586, 0.36, (1.603, 28.5)),
    (2.809, 0.413, None),  # 5
    (INF, -0.04, None),  # 6: stop
    (5.752, 0.355, (1.559, 40.4)),
    (-100.0, 0.025, None),
    (9.623, 0.25, (1.705, 14)),
    (36.593, 0.025, None),  # 10
    (22.262, 0.607, (1.544, 56)),
    (-16.431, 0.025, None),
    (4.226, 0.553, (1.544, 56)),
    (-3.073, 0.129, None),
    (-1.04, 0.27, (1.705, 14)),  # 15
    (-2.77, 0.025, None),
    (1.694, 0.55, (1.544, 56)),
    (-82.25, 0.025, None),
    (0.851, 0.42, (1.607, 26.6)),
    (0.81, 0.9, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 4.1561e-02, -1.0786e-02, 1.427e-03, 1.5132e-04, -7.6974e-05, 9.694e-06, -4.1351e-07, 0.0, 0.0),
    2: (-0.7353, -5.1039e-02, 4.774e-02, -3.2797e-02, 1.0588e-02, -1.1727e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.015542, -5.9465e-02, 6.9452e-02, 3.1088e-02, 3.5147e-02, -5.6892e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-2.2508, 1.5287e-01, 1.6362e-01, 1.9381e-01, -7.0816e-02, 2.7099e-01, 0.0, 0.0, 0.0, 0.0),
    7: (22.028, 4.1487e-02, 2.2306e-01, -7.6575e-01, 1.544e+00, -1.0668e+00, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, 2.1511e-02, -2.8098e-02, 1.3833e-02, -7.6049e-04, 7.9684e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-21.727, -4.4415e-03, 5.1928e-03, 4.903e-04, -3.2805e-04, -4.3063e-03, 0.0, 0.0, 0.0, 0.0),
    10: (-35.74, -3.7344e-03, 4.6416e-02, 2.2994e-02, -2.5933e-03, -1.6788e-02, 0.0, 0.0, 0.0, 0.0),
    11: (-73.76, 2.9832e-02, -3.8651e-03, 2.6758e-02, 4.1357e-02, -4.8197e-02, 0.0, 0.0, 0.0, 0.0),
    12: (-39.242, -4.334e-01, 4.4484e-01, -4.9113e-01, 3.4516e-01, -9.6778e-02, 0.0, 0.0, 0.0, 0.0),
    13: (-73.785, -3.2166e-01, 2.1187e-01, -9.219e-02, -3.4918e-01, 7.1527e-01, -5.6465e-01, 1.7168e-01, 0.0, 0.0),
    14: (-13.321, -1.4576e-01, -3.0991e-01, 5.2317e-01, -1.6948e-01, -3.3707e-01, 3.2199e-01, -7.8719e-02, 0.0, 0.0),
    15: (-2.5779, -1.2746e-02, -2.2671e-01, 7.2752e-01, -8.0456e-01, 2.993e-01, 3.8876e-02, -3.5632e-02, 0.0, 0.0),
    16: (1.1823, -2.2247e-01, 4.292e-01, -2.9442e-01, 1.0047e-01, -1.0458e-02, -3.097e-03, 7.1594e-04, 0.0, 0.0),
    17: (-3.7547, 6.362e-02, -6.7763e-02, 1.8006e-02, 1.4198e-03, -1.6411e-03, 2.9371e-04, -1.7109e-05, 0.0, 0.0),
    18: (-90.0, 3.4564e-01, -3.3068e-01, 1.5453e-01, -4.001e-02, 5.7236e-03, -4.2081e-04, 1.2302e-05, 0.0, 0.0),
    19: (-1.492, -3.6156e-01, 2.6346e-01, -1.7477e-01, 8.8528e-02, -2.896e-02, 5.808e-03, -6.8847e-04, 4.4227e-05, -1.186e-06),
    20: (-2.7062, -1.5043e-01, 6.7489e-02, -1.7689e-02, 3.3237e-03, -5.5787e-04, 7.9861e-05, -7.673e-06, 4.037e-07, -8.7794e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-8")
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
