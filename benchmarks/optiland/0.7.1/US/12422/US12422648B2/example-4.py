"""US12422648B2/example-4: camera lens, 9 elements, 14 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.515, 1.5, (1.5286, 76.97)),  # 1
    (8.508, 5.807, None),
    (-59.411, 1.281, (1.5365, 55.88)),
    (-33.037, 0.2, None),
    (12.857, 1.917, (1.5365, 55.88)),  # 5
    (8.885, 1.881, None),
    (INF, -0.255, None),  # 7: stop
    (32.37, 3.906, (1.7725, 49.5)),
    (-21.404, 0.5, None),
    (13.581, 3.75, (1.5365, 55.88)),  # 10
    (-26.411, 0.15, None),
    (-38.821, 1.533, (1.6397, 23.53)),
    (10.937, 1.029, None),
    (16.493, 4.2, (1.5365, 55.88)),
    (-22.301, 1.771, None),  # 15
    (13.219, 1.8, (1.5365, 55.88)),
    (12.73, 1.109, None),
    (52.762, 2.0, (1.5365, 55.88)),
    (11.433, 1.0, None),
    (INF, 1.1, (1.5168, 64.17)),  # 20
    (INF, 2.213, None),
    (INF, 1.1, (1.5168, 64.17)),
    (INF, 0.017, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 4.9321e-04, -1.5961e-05, -8.0062e-09, 2.1774e-09, 0.0, 0.0),
    4: (0.0, 1.064e-03, -2.1909e-05, -5.9067e-08, 4.4272e-09, 0.0, 0.0),
    5: (0.0, -6.3621e-04, 2.6559e-05, -5.5006e-07, 8.7074e-09, 0.0, 0.0),
    6: (0.0, -1.6198e-03, 4.7034e-05, -9.6408e-07, 1.7997e-08, 0.0, 0.0),
    8: (0.0, 1.0623e-05, -7.4896e-06, 2.2917e-07, -1.5116e-09, 0.0, 0.0),
    9: (0.0, 6.4693e-05, -6.0843e-06, 2.3106e-07, -3.5552e-09, 0.0, 0.0),
    10: (0.0, -1.1175e-04, -3.8051e-06, 2.1238e-07, -2.5931e-09, 0.0, 0.0),
    11: (0.0, -1.8786e-04, -2.0288e-05, 7.8863e-07, -8.0348e-09, 0.0, 0.0),
    12: (0.0, -5.4213e-05, -1.6359e-05, 5.4112e-07, -4.9037e-09, 0.0, 0.0),
    13: (0.0, -3.2284e-04, 8.8836e-06, -2.331e-07, 2.2812e-09, 0.0, 0.0),
    14: (0.0, -2.6587e-04, 7.898e-06, -1.249e-07, 2.683e-09, -4.1934e-11, 0.0),
    15: (0.0, -5.5898e-04, 2.6826e-05, -7.3072e-07, 1.4964e-08, -1.2145e-10, 0.0),
    16: (0.0, -1.3371e-03, 4.1179e-06, -2.094e-07, 5.1191e-09, -3.3205e-11, 0.0),
    17: (0.0, -3.8694e-04, -1.4674e-05, 4.099e-07, -5.1913e-09, 2.4471e-11, 0.0),
    18: (0.0, -1.0968e-03, 3.4071e-05, -5.6814e-07, 5.7289e-09, -3.671e-11, 1.1829e-13),
    19: (0.0, -1.7607e-03, 3.7552e-05, -7.6496e-07, 1.0336e-08, -7.5071e-11, 2.1462e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422648B2/example-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 19, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[18:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
