"""US8390940B2/embodiment-9: miniature camera lens, 6 elements, 2.67 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.67 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.13574, 0.332, (1.544, 55.9)),
    (-24.5123, 0.054, None),
    (-9.2376, 0.188, (1.633, 23.4)),
    (6.7896, 0.123, None),  # 5
    (-19.3896, 0.2, (1.634, 23.8)),
    (4.2199, 0.08, None),
    (1.68073, 0.214, (1.583, 30.2)),
    (1.8709, 0.23, None),
    (-4.1017, 0.399, (1.544, 55.9)),  # 10
    (-0.84884, 0.37, None),
    (-6.2874, 0.2, (1.544, 55.9)),
    (1.08831, 0.3, None),
    (INF, 0.242, (1.517, 64.2)),
    (INF, 0.269, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.599614, 3.31753e-02, -6.08529e-02, -4.35372e-03, -3.01361e-01, -6.71808e-01, 0.0, 0.0),
    3: (-30.0, -3.2162e-02, -5.17978e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.0, -1.20424e-02, 8.68068e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-66.2947, -1.49255e-01, -4.31877e-01, 3.14797e-01, -2.27756e+00, 2.98465e+00, 0.0, 0.0),
    6: (-90.0, -1.82932e-01, -9.17964e-01, 2.8792e-01, 1.24187e+00, 1.15659e+00, 0.0, 0.0),
    7: (30.3452, -1.0744e-01, -8.50076e-02, 2.95039e-01, -5.58944e-02, 9.56404e-01, 0.0, 0.0),
    8: (-22.0284, -9.1656e-02, -6.38013e-02, 1.95004e-01, 3.38471e-02, -6.55069e-01, 0.0, 0.0),
    9: (-19.9964, -1.1983e-01, -3.89992e-02, 4.51386e-02, 3.70288e-02, -5.36861e-02, 0.0, 0.0),
    10: (15.828, -4.95977e-03, -3.22859e-02, 1.4413e+00, -5.42536e+00, 9.01915e+00, -7.63461e+00, 2.6945e+00),
    11: (-3.02824, -1.03054e-01, 9.16833e-02, 6.31677e-01, -6.40849e-01, -1.61808e-01, 3.66909e-01, -1.05276e-01),
    12: (-6.89203, -4.89512e-01, 7.23507e-01, -6.39357e-01, 3.83154e-01, -1.46306e-01, 3.14887e-02, -2.88545e-03),
    13: (-8.84713, -3.25473e-01, 3.57829e-01, -3.10111e-01, 1.77159e-01, -6.43948e-02, 1.31043e-02, -1.11644e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8390940B2/embodiment-9")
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
