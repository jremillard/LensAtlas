"""US8917458B2/embodiment-10: miniature camera lens, 5 elements, 3.27 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.27 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.66174, 0.406, (1.544, 55.9)),  # 1
    (-30.9215, 0.07, None),
    (INF, 0.283, None),  # 3: stop
    (3.8911, 0.294, (1.65, 21.4)),
    (1.73113, 0.272, None),  # 5
    (2.67636, 0.288, (1.544, 55.9)),
    (2.27614, 0.114, None),
    (2.46925, 0.891, (1.53, 55.8)),
    (-1.83587, 0.365, None),
    (1.70808, 0.416, (1.544, 55.9)),  # 10
    (0.78846, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-20.0, 1.12742e-01, -1.7953e-01, 1.88315e-01, -1.85499e-01, 3.453e-02, -2.45455e-02),
    2: (-1.0, -7.58001e-02, 7.06315e-03, -7.17476e-02, 4.40269e-02, -8.40747e-02, 1.78184e-03),
    4: (-8.41642, -3.00531e-01, 1.78154e-02, 1.82275e-01, -7.52618e-01, 8.26279e-01, -3.89752e-01),
    5: (-10.0165, -1.10237e-01, -1.21413e-01, 2.15304e-01, -4.49481e-01, 3.17005e-01, -6.83779e-02),
    6: (2.24021, -2.04733e-01, 8.2042e-03, 2.39639e-01, -4.66546e-01, 2.12429e-01, 2.16926e-02),
    7: (-14.7667, -1.89861e-01, -9.79423e-02, 1.12647e-01, -6.73729e-02, 4.53944e-02, 1.51303e-03),
    8: (-0.604697, -6.66878e-02, 3.64267e-02, -2.05972e-01, 3.11425e-01, -1.69347e-01, 3.13273e-02),
    9: (-4.26437, 4.8396e-04, 1.56156e-01, -1.25587e-01, 6.56187e-02, -1.7798e-02, 1.32205e-03),
    10: (-18.7634, -2.4189e-01, 2.42464e-02, 4.79167e-02, -1.34192e-02, -4.97935e-03, 1.6971e-03),
    11: (-3.98552, -1.66482e-01, 7.04382e-02, -1.90784e-02, 2.11169e-03, 5.79001e-05, -3.34137e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8917458B2/embodiment-10")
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
