"""US12717117B2/embodiment-5: wide-angle lens, 6 elements, 3.14 mm, f/2.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.14 / 2.36

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.7184, 0.2, (1.566, 37.4)),  # 1
    (1.5656, 0.923, None),
    (INF, 0.0, None),  # 3: stop
    (21.5263, 0.577, (1.544, 56)),
    (-1.8493, 0.1, None),  # 5
    (INF, 4.2, (1.803, 46.8)),
    (INF, 0.5, None),
    (40.5041, 0.3, (1.686, 18.4)),
    (4.0838, 0.03, None),
    (5.7798, 1.329, (1.544, 56)),  # 10
    (3.9302, 0.795, None),
    (INF, -0.755, None),
    (2.0039, 1.5, (1.544, 56)),
    (-2.2278, 0.16, None),
    (1.7416, 0.43, (1.686, 18.4)),  # 15
    (1.1029, 0.957, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-32.9319, -9.7509879e-03, -4.3410797e-02, 5.2015108e-02, -5.8275399e-02, 4.5475475e-02, -1.9653132e-02, 3.4251365e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-4.14691, 1.391216e-01, -6.3571511e-02, -2.8491174e-02, 1.8027247e-01, -2.6830046e-01, 2.1213703e-01, -6.540417e-02, 0.0, 0.0, 0.0, 0.0),
    4: (18.9468, -3.976847e-04, 1.9340196e-02, -1.3821667e-01, 4.2855966e-01, -7.0101264e-01, 5.8431848e-01, -1.9367259e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-0.456596, -1.3579456e-02, 9.847285e-03, -5.0180652e-02, 8.7123693e-02, -9.0041093e-02, 4.922594e-02, -1.0319229e-02, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -2.665415e-02, 2.5865796e-02, -7.8141747e-03, -9.2471749e-03, 1.3075105e-02, -8.2060708e-03, 3.1487003e-03, -7.8051576e-04, 1.2242915e-04, -1.1071275e-05, 4.3977557e-07),
    9: (-5.93172, -2.3194267e-02, 3.1788965e-02, -2.2091146e-02, 1.0766429e-02, -4.109341e-03, 1.2154343e-03, -2.5919174e-04, 3.6317578e-05, -2.9444335e-06, 1.0373436e-07, 0.0),
    10: (-4.75761, 2.3311389e-02, -2.8389085e-02, 2.7842347e-02, -1.7342149e-02, 6.8805911e-03, -1.7823566e-03, 3.0162678e-04, -3.2206816e-05, 1.9732032e-06, -5.3001904e-08, 0.0),
    11: (-89.9969, 6.9218339e-02, -1.0677887e-01, 5.4570371e-02, -1.6684337e-02, 3.3909761e-03, -4.4853436e-04, 3.3469489e-05, -8.4700815e-07, -2.2333825e-08, 0.0, 0.0),
    13: (-14.7079, 1.1088098e-01, -8.1680784e-02, 3.9091732e-02, -1.4127835e-02, 3.5207066e-03, -5.5787288e-04, 5.3141849e-05, -2.7720431e-06, 6.0870015e-08, 0.0, 0.0),
    14: (-15.4661, -1.0985139e-01, 2.1108853e-01, -1.5965752e-01, 6.9884574e-02, -1.9988397e-02, 3.8561675e-03, -4.9385008e-04, 3.991395e-05, -1.8317203e-06, 3.623394e-08, 0.0),
    15: (-1.58239, -7.0861889e-02, 8.2273836e-02, -1.0232548e-01, 5.6862427e-02, -1.7813222e-02, 3.4616328e-03, -4.2659011e-04, 3.2445631e-05, -1.3885837e-06, 2.5555759e-08, 0.0),
    16: (-1.41782, -5.0492094e-02, -4.5016179e-02, 2.8150909e-02, -7.4749631e-03, 1.1052455e-03, -9.3233757e-05, 4.1740645e-06, -7.6726504e-08, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12717117B2/embodiment-5")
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
