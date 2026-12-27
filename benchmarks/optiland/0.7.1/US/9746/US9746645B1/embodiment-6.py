"""US9746645B1/embodiment-6: miniature camera lens, 6 elements, 6.818 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.818 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.208, None),  # 1: stop
    (6.264577482, 1.03, (1.545, 55.96)),
    (15.95420025, 0.0, None),
    (INF, 0.539, None),
    (6.539818499, 0.42, (1.642, 22.46)),  # 5
    (4.701842187, 0.316, None),
    (-55.08955165, 0.804, (1.545, 55.96)),
    (37.74867922, 0.1, None),
    (5.151705426, 1.084, (1.545, 55.96)),
    (-28.56269891, 1.071, None),  # 10
    (-3.798094812, 1.6, (1.545, 55.96)),
    (-1.917611538, 0.1, None),
    (4.340492538, 1.237, (1.642, 22.46)),
    (1.802984477, 1.422, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.955429, 1.662411e-03, -3.313249e-04, -1.155642e-04, 1.75847e-04, -8.432801e-05, 1.743503e-05, -1.411008e-06, 1.181645e-09),
    3: (0.0, -8.13028e-03, 2.373055e-03, -1.79508e-03, 7.469418e-04, -1.897586e-04, 2.52579e-05, -1.464132e-06, 0.0),
    5: (0.0, -2.571481e-02, -1.38531e-03, 1.01603e-03, -4.111754e-04, 1.161136e-04, -1.802905e-05, 9.482279e-07, 0.0),
    6: (-13.42063, -1.12898e-03, -6.085644e-03, 2.663015e-03, -7.190347e-04, 1.191082e-04, -1.118093e-05, 4.408408e-07, 0.0),
    7: (0.0, 1.060999e-02, -5.528894e-03, 2.60894e-03, -7.611866e-04, 1.184948e-04, -9.827191e-06, 3.455075e-07, 0.0),
    8: (0.0, -1.232767e-02, -2.417219e-03, 4.934894e-04, 1.762668e-04, -6.598018e-05, 7.306262e-06, -2.698999e-07, 0.0),
    9: (-0.5515447, -1.616212e-02, 2.320539e-03, -1.579033e-03, 4.83901e-04, -7.34225e-05, 5.415816e-06, -1.534863e-07, 0.0),
    10: (0.0, -5.362487e-03, 4.117621e-03, -2.031325e-03, 4.086486e-04, -4.384614e-05, 2.478512e-06, -5.720281e-08, 0.0),
    11: (0.05446828, -1.121884e-02, 3.703769e-03, -6.058662e-04, -2.024576e-05, 1.549633e-05, -1.379098e-06, 3.830907e-08, 0.0),
    12: (-1.204464, 1.198927e-02, -3.250735e-03, 5.896183e-04, -9.03962e-05, 8.911511e-06, -4.488463e-07, 8.920949e-09, 0.0),
    13: (-19.91995, 8.763047e-03, -2.476974e-03, 3.091503e-04, -2.569637e-05, 1.313381e-06, -3.67139e-08, 4.263517e-10, 0.0),
    14: (-4.215265, -4.425719e-04, -2.630633e-04, 2.287113e-05, -1.089153e-06, 3.060474e-08, -4.734783e-10, 3.083431e-12, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746645B1/embodiment-6")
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
