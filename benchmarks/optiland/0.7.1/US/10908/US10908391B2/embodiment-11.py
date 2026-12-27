"""US10908391B2/embodiment-11: miniature camera lens, 4 elements, 3.86 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 700.0
STOP = 3
EPD = 3.86 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.832, 1.03, (1.634, 20.4)),  # 1
    (4.848, 0.196, None),
    (INF, 0.478, None),  # 3: stop
    (-2.916, 0.246, (1.634, 20.4)),
    (-14.597, -0.064, None),  # 5
    (INF, 0.178, None),
    (7.805, 0.855, (1.634, 20.4)),
    (-4.898, 0.543, None),
    (1.558, 0.485, (1.594, 26)),
    (1.154, 0.5, None),  # 10
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.7074, 3.9754e-02, 5.7041e-02, -1.1943e-01, 1.3516e-01, -8.4216e-02, 2.7724e-02, -3.7578e-03, 0.0, 0.0),
    2: (-97.097, 1.0371e-01, -1.4969e-01, 2.0262e-01, -2.0963e-01, 1.438e-01, -5.8533e-02, 1.0174e-02, 0.0, 0.0),
    4: (5.0637, -1.9049e-01, 6.4918e-01, -1.3257e+00, 1.7213e+00, -1.2469e+00, 4.5739e-01, -6.197e-02, 0.0, 0.0),
    5: (-90.0, -4.4647e-01, 1.0772e+00, -1.728e+00, 1.7654e+00, -9.9936e-01, 2.7837e-01, -2.6994e-02, 0.0, 0.0),
    7: (1.5477, -2.8317e-01, 8.5391e-02, 1.1385e+00, -3.7764e+00, 6.016e+00, -5.5581e+00, 3.0487e+00, -9.2466e-01, 1.1953e-01),
    8: (-1.4853, -2.1393e-01, 3.1069e-01, -5.3029e-01, 6.8891e-01, -5.9634e-01, 3.2639e-01, -1.0614e-01, 1.8515e-02, -1.3281e-03),
    9: (-4.8741, -3.2453e-01, 1.3588e-01, -4.6932e-02, 2.3882e-02, -9.3968e-03, 2.1914e-03, -2.9322e-04, 2.099e-05, -6.2488e-07),
    10: (-1.651, -3.4447e-01, 2.1804e-01, -1.0547e-01, 3.5712e-02, -7.9151e-03, 1.0792e-03, -8.047e-05, 2.3464e-06, 1.54e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-11")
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
