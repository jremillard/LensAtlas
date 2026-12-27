"""US10247918B1/embodiment-1: miniature camera lens, 7 elements, 3.899 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.899 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.12, None),  # 1: stop
    (16.537, 0.22, (1.6397, 23.53)),
    (9.92, 0.03, None),
    (2.318, 0.61, (1.5352, 56.09)),
    (-7.422, 0.602, None),  # 5
    (-11.766, 0.21, (1.8211, 24.06)),
    (17.985, 0.16, None),
    (-3.891, 0.272, (1.6509, 21.52)),
    (-4.808, 0.189, None),
    (-3.981, 0.739, (1.5352, 56.09)),  # 10
    (-1.016, 0.035, None),
    (-54.202, 0.706, (1.5352, 56.09)),
    (4.32, 0.045, None),
    (2.473, 0.33, (1.6713, 19.24)),
    (1.1, 0.6, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.6336e-03, 3.5068e-02, -1.3467e-02, -7.437e-02, 5.2243e-02, 2.4215e-02, -1.5735e-02),
    3: (0.0, 9.4826e-02, -6.6278e-02, 5.2906e-02, -3.948e-02, -7.3847e-02, 1.1808e-01, -3.2561e-02),
    4: (1.1663, 8.2315e-02, -1.1914e-01, 7.1365e-02, 2.4941e-02, -8.8062e-02, 3.2183e-02, 9.2629e-03),
    5: (0.0, -5.2302e-02, 7.1172e-02, -1.4842e-01, 1.6844e-01, 2.5778e-03, -1.6754e-01, 9.1292e-02),
    6: (16.739, -7.0051e-02, 5.2099e-02, -5.0589e-02, 2.1558e-02, 4.4603e-03, -9.3873e-03, 5.9567e-03),
    7: (0.0, -1.8625e-02, 4.8511e-02, -3.4969e-02, -4.21e-03, 1.0141e-03, -4.4953e-04, 6.4048e-04),
    8: (4.8651, -7.4142e-03, 3.3072e-02, 3.9115e-02, -1.4303e-02, -1.2331e-02, -7.0917e-04, -3.64e-04),
    9: (2.7147, -7.0811e-02, 5.3778e-02, -8.8161e-03, 1.7961e-02, 4.0701e-03, -6.126e-03, 1.2698e-04),
    10: (0.77527, -3.7247e-03, 2.3679e-02, 1.873e-03, -2.3494e-03, -6.8186e-04, 2.4105e-04, 5.9512e-06),
    11: (-3.1899, -4.0838e-02, 3.618e-02, -5.4097e-03, -2.2685e-04, -1.6028e-05, 0.0, 0.0),
    12: (0.0, -5.9929e-03, 1.8029e-03, -3.9514e-04, -1.0464e-04, 2.7778e-05, -1.8698e-06, 0.0),
    13: (-0.14964, -1.8533e-02, -6.0504e-04, 2.7972e-04, -1.2219e-04, 1.299e-05, -9.5803e-08, -5.805e-08),
    14: (-2.5124, -4.382e-02, 4.2097e-03, -1.876e-04, 8.2632e-06, 2.3672e-06, -2.2163e-07, -1.396e-08),
    15: (-5.0867, -2.7477e-02, 2.4814e-03, -7.4505e-05, 2.8521e-07, 1.2088e-06, -9.2254e-08, -6.5749e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247918B1/embodiment-1")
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
