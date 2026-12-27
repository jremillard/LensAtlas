"""US9279960B2/embodiment-4: miniature camera lens, 6 elements, 3.7 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.7 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (3.087, 0.261, (1.544, 55.9)),
    (6.415, 0.109, None),
    (7.688, 0.648, (1.544, 55.9)),
    (-3.438, 0.509, None),  # 5
    (-2.579, 0.361, (1.65, 21.5)),
    (-16.608, 0.349, None),
    (-1.266, 0.251, (1.608, 25.7)),
    (-1.807, 0.05, None),
    (9.866, 0.552, (1.544, 55.9)),  # 10
    (-4.219, 0.05, None),
    (1.179, 0.8, (1.535, 55.7)),
    (1.05, 0.9, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.447, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.3664, -8.4448e-02, 9.6698e-02, -5.8481e-01, 1.2846e+00, -1.5774e+00, 8.2614e-01, 0.0),
    3: (-13.891, -1.4954e-01, 5.147e-03, -3.8746e-02, -2.6886e-02, 7.708e-02, 8.4268e-02, 0.0),
    4: (-1.0, -1.2079e-01, -1.0423e-03, 5.756e-03, -1.7873e-01, 3.2189e-01, -1.3286e-01, 0.0),
    5: (2.0176, -1.1734e-01, -4.2873e-02, 9.3931e-02, -1.9448e-01, 1.7135e-01, -6.0246e-02, 0.0),
    6: (-1.0, -2.5123e-01, -1.5015e-01, 4.5875e-01, -5.6152e-01, 4.5001e-01, -1.9106e-01, 3.3663e-02),
    7: (-1.0, -2.7076e-02, -2.6266e-01, 5.7127e-01, -5.9551e-01, 3.2062e-01, -9.0182e-02, 1.1189e-02),
    8: (-6.1262, -4.4943e-02, 1.1271e-01, -5.2082e-02, 3.5582e-04, -1.8934e-03, 1.6823e-03, 0.0),
    9: (-6.7051, -1.5243e-01, 1.4513e-01, -1.51e-01, 1.3173e-01, -5.7782e-02, 1.1877e-02, -9.1711e-04),
    10: (3.0, 2.1919e-01, -2.2769e-01, 1.2617e-01, -5.1404e-02, 1.1922e-02, -1.1176e-03, 0.0),
    11: (2.7581, 2.3709e-01, -1.1842e-01, -1.3689e-03, 2.0173e-02, -8.635e-03, 1.6648e-03, -1.253e-04),
    12: (-1.8645, -1.222e-01, 6.5914e-03, 1.0046e-02, -3.1938e-03, 4.4254e-04, -3.0192e-05, 8.1357e-07),
    13: (-2.6846, -7.4698e-02, 1.1434e-02, 2.616e-03, -1.3286e-03, 2.1631e-04, -1.6124e-05, 4.6028e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9279960B2/embodiment-4")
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
