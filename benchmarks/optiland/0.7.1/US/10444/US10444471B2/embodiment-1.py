"""US10444471B2/embodiment-1: miniature camera lens, 7 elements, 4.44 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.44 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.5, None),  # 1: stop
    (2.12, 0.694, (1.545, 56)),
    (48.561, 0.06, None),
    (9.556, 0.2, (1.614, 26)),
    (3.15, 0.52, None),  # 5
    (63.33, 0.328, (1.669, 19.5)),
    (177.82, 0.334, None),
    (-12.61, 0.788, (1.544, 56)),
    (-2.473, 0.054, None),
    (2.388, 0.201, (1.66, 20.4)),  # 10
    (1.784, 0.463, None),
    (9.877, 0.663, (1.584, 28.2)),
    (-12.228, 0.665, None),
    (-113.574, 0.389, (1.584, 28.2)),
    (2.13, 0.35, None),  # 15
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.152, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18036, -5.4555e-04, 5.4218e-03, -5.6426e-03, 3.3211e-03, -6.8628e-04, 0.0, 0.0),
    3: (90.0, -2.9552e-02, 6.2024e-02, -4.3576e-02, 9.0875e-03, 3.9238e-03, -1.6358e-03, 0.0),
    4: (-39.112, -8.4469e-02, 1.4725e-01, -1.1673e-01, 4.3431e-02, -2.0588e-03, -1.7913e-03, 0.0),
    5: (-19.802, 1.7643e-02, 2.1179e-02, -2.733e-03, -1.4146e-02, 9.9118e-03, -9.7397e-04, 0.0),
    6: (-90.0, -6.3104e-02, -1.7475e-02, 2.1625e-02, -2.7639e-02, 1.2453e-02, 0.0, 0.0),
    7: (90.0, -5.1541e-02, -2.3378e-03, -2.4486e-03, -3.2641e-03, 3.2379e-03, 0.0, 0.0),
    8: (53.522, -5.7793e-03, 2.1567e-02, -2.3802e-02, 7.7682e-03, -7.0966e-04, 0.0, 0.0),
    9: (-2.245, 1.3132e-02, -3.3113e-03, -3.5226e-03, 5.4456e-04, 4.0255e-05, 0.0, 0.0),
    10: (-17.064, 1.2959e-02, -1.7434e-02, 4.273e-03, -6.3317e-04, 4.543e-05, 0.0, 0.0),
    11: (-8.4098, 7.6265e-03, -1.4463e-02, 3.8493e-03, -4.2592e-04, 1.7721e-05, 0.0, 0.0),
    12: (-13.335, 3.7445e-02, -2.197e-02, 4.6489e-03, -4.8571e-04, 2.5984e-05, -6.4856e-07, 6.129e-09),
    13: (-4.3422, 6.1925e-02, -2.8848e-02, 7.4468e-03, -1.2378e-03, 1.3032e-04, -7.7348e-06, 1.9306e-07),
    14: (90.0, -7.1855e-02, 1.5117e-02, -1.1575e-03, 3.0735e-05, 0.0, 0.0, 0.0),
    15: (-6.5771, -4.5948e-02, 1.2092e-02, -2.0735e-03, 1.9598e-04, -9.0465e-06, 1.5929e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-1")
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
