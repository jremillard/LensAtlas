"""US12181730B2/embodiment-3: telephoto lens, 5 elements, 13.79 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 13.79 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.615, None),  # 1: stop
    (4.378, 2.1, (1.613, 59)),
    (-10.92, 0.068, None),
    (16.219, 0.542, (1.693, 33.7)),
    (2.331, 0.545, None),  # 5
    (82.048, 1.815, (1.559, 40.4)),
    (-3.938, 0.03, None),
    (94.826, 0.396, (1.697, 16.3)),
    (-104.586, -0.042, None),
    (INF, 0.081, None),  # 10
    (2.171, 0.33, (1.607, 26.6)),
    (1.582, 1.68, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 6.82, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2243, -6.2017e-04, -1.6305e-04, 3.5995e-06, -5.0286e-06, 0.0, 0.0, 0.0),
    3: (0.0, 9.6393e-03, -2.0127e-03, 5.2113e-04, -1.144e-04, 9.0521e-06, 0.0, 0.0),
    4: (9.2274, -2.6718e-02, 5.2581e-03, 3.8679e-04, -2.6609e-04, 3.0922e-05, -8.035e-07, 0.0),
    5: (-0.2484, -3.2785e-02, 1.2957e-03, 4.6515e-04, 3.2216e-04, -1.2195e-04, 1.181e-05, 0.0),
    6: (0.0, 3.5963e-02, -1.2071e-02, 1.7758e-03, 3.2488e-04, -9.9852e-05, 7.3185e-06, 0.0),
    7: (-1.4667, 2.3939e-02, -7.1268e-03, 4.2197e-03, -2.2809e-03, 6.2455e-04, -6.1859e-05, 0.0),
    8: (-90.0, -5.3559e-03, -1.3356e-02, 1.5078e-02, -7.3687e-03, 1.5262e-03, -6.8346e-05, -1.0377e-05),
    9: (-90.0, -2.047e-02, -6.7302e-03, 1.4768e-02, -8.5473e-03, 2.1814e-03, -2.2751e-04, 4.9392e-06),
    11: (-0.0022269, -1.2681e-01, 2.6902e-02, 2.019e-03, -5.4101e-03, 1.8754e-03, -2.6115e-04, 1.1135e-05),
    12: (-2.331, -9.8525e-02, 4.1788e-02, -1.3088e-02, 2.5116e-03, -2.2978e-04, 5.0503e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12181730B2/embodiment-3")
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
