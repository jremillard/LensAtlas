"""US10928608B2/embodiment-4: wide-angle lens, 6 elements, 3.68 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.68 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.027, 0.427, (1.545, 56.1)),  # 1
    (7.423, 0.17, None),
    (INF, 0.238, None),  # 3: stop
    (-6.875, 0.519, (1.544, 56)),
    (-1.69, -0.225, None),  # 5
    (INF, 0.25, None),
    (-10.613, 0.244, (1.584, 28.2)),
    (3.057, 0.193, None),
    (8.386, 0.504, (1.544, 56)),
    (8.572, 0.596, None),  # 10
    (-5.453, 1.369, (1.544, 56)),
    (-1.032, 0.02, None),
    (2.024, 0.645, (1.639, 23.3)),
    (0.803, 1.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.5693, 3.8895e-03, -8.2451e-03, -1.0383e-03, -7.0944e-03, 4.6432e-03, -7.9571e-04, 0.0, 0.0, 0.0),
    2: (13.301, -2.5785e-02, -1.7692e-02, -1.4347e-02, 2.9663e-02, -1.8053e-02, 4.1971e-03, 0.0, 0.0, 0.0),
    4: (-7.5315, -6.8667e-02, -3.2007e-02, 1.1115e-02, -8.9473e-02, 7.7368e-02, -4.1849e-02, 0.0, 0.0, 0.0),
    5: (-0.32797, 3.3715e-02, -1.6517e-01, 1.7172e-01, -2.4685e-01, 2.3307e-01, -1.0526e-01, 0.0, 0.0, 0.0),
    7: (-57.05, -1.2099e-01, 1.8169e-01, -5.9337e-01, 9.5079e-01, -9.483e-01, 5.4404e-01, -1.4176e-01, 0.0, 0.0),
    8: (-50.828, -5.673e-03, -8.1085e-03, -2.1253e-02, 2.5747e-02, -1.3514e-02, 3.2552e-03, -2.615e-04, 0.0, 0.0),
    9: (7.5856, -1.3611e-01, 1.2014e-01, -1.3633e-01, 1.1331e-01, -6.1611e-02, 1.8944e-02, -2.3725e-03, 0.0, 0.0),
    10: (5.5099, -9.0477e-02, 2.9455e-02, -1.2203e-02, -2.7481e-03, 3.8449e-03, -1.4399e-03, 2.1072e-04, 0.0, 0.0),
    11: (4.3122, -1.0921e-02, 3.3467e-03, -1.4318e-02, 2.5673e-02, -1.9059e-02, 7.5614e-03, -1.6809e-03, 1.9825e-04, -9.7125e-06),
    12: (-3.5463, -1.06e-01, 5.9281e-02, -3.0263e-02, 1.152e-02, -2.8898e-03, 5.4295e-04, -7.6448e-05, 6.6165e-06, -2.4712e-07),
    13: (-0.89097, -1.2142e-01, 4.814e-02, -1.3618e-02, 2.5776e-03, -3.2675e-04, 2.7272e-05, -1.4307e-06, 4.2617e-08, -5.4896e-10),
    14: (-3.2989, -4.1327e-02, 1.56e-02, -3.7318e-03, 5.6461e-04, -5.5095e-05, 3.4504e-06, -1.339e-07, 2.9349e-09, -2.7837e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-4")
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
