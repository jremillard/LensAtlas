"""US12468121B2/embodiment-8: wide-angle lens, 6 elements, 2.82 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.82 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.093, None),  # 1: stop
    (1.9934, 0.4, (1.545, 56.1)),
    (6.8204, 0.028, None),
    (INF, 0.236, None),
    (-5.551, 0.18, (1.566, 37.4)),  # 5
    (11.446, -0.037, None),
    (INF, 0.11, None),
    (3.7304, 0.709, (1.544, 56)),
    (-2.3871, 0.327, None),
    (-0.7301, 0.26, (1.686, 18.4)),  # 10
    (-1.305, 0.03, None),
    (2.2553, 0.461, (1.544, 56)),
    (-20.4194, 0.035, None),
    (0.7165, 0.3, (1.544, 56)),
    (0.6165, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-3.50302, 3.7317535e-02, -8.64591662e-02, 1.32865953e-01, -2.58439892e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (19.2765, -9.85425312e-02, -1.09051201e-01, -4.10988601e-02, -1.57371158e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-16.9204, -3.41599261e-01, 2.37153817e-01, -6.00757812e-01, 9.4945273e-01, -6.05370549e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-43.9087, -4.8187239e-01, 5.86888738e-01, -7.05153026e-01, 9.17900888e-01, -4.80145188e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-88.2365, -8.80151902e-02, -1.09490415e-01, 3.1895154e-01, -3.64676389e-01, 1.1558542e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.223133, -9.54997064e-02, -1.13865732e-01, 6.22698515e-01, -1.3212052e+00, 1.2810036e+00, -5.61301769e-01, 8.1915688e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -3.2341307e-02, -1.34564178e-01, 2.21880853e+00, -6.31203199e+00, 9.60311953e+00, -9.40784134e+00, 6.70089601e+00, -3.54510374e+00, 1.21049119e+00, -1.89220845e-01, 0.0, 0.0, 0.0, 0.0),
    11: (-0.606777, -4.03083012e-01, 8.99509907e-01, -9.80133507e-01, 6.47147501e-01, -2.17474219e-01, 2.83404146e-02, 2.03414967e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-6.56768, 2.27372263e-02, 1.42908889e-01, -4.11953201e-01, 4.47555964e-01, -2.7321213e-01, 9.92485931e-02, -2.1663162e-02, 2.80014011e-03, -2.02963818e-04, 6.77916451e-06, 0.0, 0.0, 0.0, 0.0),
    13: (-78.984, 3.22895915e-01, -1.95797784e-01, -2.0847642e-01, 4.03801641e-01, -3.06050747e-01, 1.35713784e-01, -3.70418873e-02, 5.77243701e-03, -3.27393912e-04, -4.02363037e-05, 7.62529788e-06, -3.60873394e-07, 0.0, 0.0),
    14: (-3.79363, 1.08524743e-01, -7.07045677e-01, 1.21124342e+00, -1.45315177e+00, 1.19472573e+00, -6.63947529e-01, 2.54387418e-01, -6.84670504e-02, 1.30061132e-02, -1.71851593e-03, 1.51496397e-04, -8.14710499e-06, 2.16718016e-07, -1.25937199e-09),
    15: (-2.16802, -1.93318942e-01, 5.19928847e-02, 1.35566465e-02, -3.05470418e-02, 2.71246404e-02, -1.56612062e-02, 6.14854695e-03, -1.67340861e-03, 3.16696471e-04, -4.09287899e-05, 3.4416155e-06, -1.69365042e-07, 3.69174746e-09, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
