"""US9823445B2/embodiment-8: wide-angle lens, 7 elements, 1.4 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.4 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-100.0, 1.541, (1.544, 55.9)),  # 1
    (4.524, 1.689, None),
    (-63.636, 1.171, (1.544, 55.9)),
    (1.602, 1.14, None),
    (-1.976, 0.599, (1.535, 55.8)),  # 5
    (-166.721, 0.05, None),
    (1.443, 1.233, (1.583, 30.2)),
    (-200.0, 0.238, None),
    (INF, 0.317, None),  # 9: stop
    (1.968, 1.768, (1.535, 55.8)),  # 10
    (-0.622, 0.01, (1.514, 38.8)),
    (-0.689, 1.14, (1.639, 23.5)),
    (-2.783, 0.909, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.731, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-23.563, -4.4389e-07, 7.7748e-06, -2.5278e-08, 0.0, 0.0),
    2: (-1.8341, 2.5198e-04, 2.2453e-04, 0.0, 0.0, 0.0),
    3: (80.82, 4.9465e-03, -9.4229e-05, 2.4467e-04, -7.3732e-05, 0.0),
    4: (-0.3032, -9.9467e-02, 5.7424e-02, -4.8915e-02, 1.1525e-02, 0.0),
    5: (-7.9112, -1.7961e-01, -4.374e-02, 9.5966e-02, -2.6717e-02, 0.0),
    6: (88.125, -1.3223e-01, 3.2323e-02, 5.7061e-03, -2.3354e-03, 0.0),
    7: (-2.2743, -5.4753e-02, 5.4856e-02, -5.4114e-02, 2.0294e-02, 0.0),
    8: (-34.741, -4.2199e-02, 4.4315e-02, -7.5117e-02, 5.4885e-02, 0.0),
    10: (-10.47, 1.1735e-01, -3.0787e-01, 5.6642e-01, -5.2683e-01, 1.9351e-01),
    11: (-1.2262, 1.1634e+00, -3.3758e+00, 4.2768e+00, -2.5238e+00, 3.8156e-01),
    12: (-0.77229, 5.5067e-01, -9.2014e-01, 1.608e+00, -1.5256e+00, 3.5373e-01),
    13: (-1.2678, 4.9056e-02, 1.8194e-02, -1.9358e-02, 4.7792e-04, 9.7202e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823445B2/embodiment-8")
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
