"""US12287467B2/example-17: zoom lens, 16 elements, 18.55 to 193.93 mm, f/3.61 to 6.51. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d29
    1: (18.55, 3.61, 0.8, 24.2851, 1.3052, 12.718, 10.7863),
    2: (52.66, 4.91, 27.3701, 9.2277, 4.1799, 9.8433, 27.3703),
    3: (193.93, 6.51, 60.2331, 1.7154, 1.3344, 12.6888, 49.9001),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 0.0, -6.2654378e-06, -2.0147307e-06, 2.2616196e-08, 1.0879495e-08, -5.8663423e-10, -8.308171e-12, 8.5219597e-13),
    7: (0.0, 2.5097273e-20, 8.1782638e-06, -4.3704873e-06, 1.0885976e-07, 2.6553138e-08, -2.1904828e-09, -2.1082053e-10, 8.8881858e-12),
    11: (0.0, -8.6736174e-20, 1.2192618e-04, -1.7203302e-05, -8.0738008e-07, 3.3883728e-07, -8.3352523e-09, -1.8098039e-09, 8.7434805e-11),
    12: (0.0, 0.0, 7.5015223e-05, -1.5581264e-05, -8.7698469e-07, 3.0240561e-07, -5.1441492e-09, -1.8336798e-09, 7.4518758e-11),
    14: (0.0, 0.0, -2.302135e-05, 5.1771992e-06, -9.5807766e-07, 1.2530688e-08, 1.3555655e-08, -5.4696821e-10, -1.3053596e-10),
    15: (0.0, -2.1684043e-20, 3.5189647e-05, 3.0792785e-06, -1.0286882e-07, 4.9242736e-09, 5.5248852e-09, -4.4379471e-10, -7.3841753e-11),
    21: (0.0, -5.5511151e-18, -3.8539869e-05, -2.3729041e-05, 1.0282464e-05, -2.4967243e-06, 3.7181057e-07, -3.1672631e-08, 1.0929599e-09),
    22: (0.0, -1.3877788e-18, 4.7080565e-05, -1.8411709e-05, 7.0877417e-06, -1.6723688e-06, 2.5504276e-07, -2.2713647e-08, 8.1484245e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (75.30114, 1.7, (1.72825, 28.46)),  # 1
        (50.80097, 7.51, (1.497, 81.61)),
        (683.03583, 0.15, None),
        (74.58661, 3.724, (1.618, 63.33)),
        (207.21827, d5, None),  # 5
        (33.8408, 1.6, (1.80625, 40.91)),
        (10.77295, 6.935, None),
        (-57.63231, 0.71, (1.8515, 40.78)),
        (114.46394, 4.019, (1.86966, 20.02)),
        (-24.39714, 0.709, None),  # 10
        (-18.2133, 0.7, (1.854, 40.38)),
        (-88.96722, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.67262, 5.117, (1.58313, 59.38)),
        (-100.00057, 0.15, None),  # 15
        (32.75376, 4.926, (1.48749, 70.24)),
        (-15.79372, 0.15, None),
        (-22.44428, 0.6, (1.762, 40.1)),
        (11.63759, 3.01, (1.497, 81.54)),
        (24.22068, 2.0, None),  # 20
        (15.99503, 4.98, (1.4971, 81.56)),
        (-21.62268, d22, None),
        (899.16307, 2.0, (1.85026, 32.27)),
        (-33.93007, 0.61, (1.618, 63.33)),
        (15.95515, d25, None),  # 25
        (-28.61803, 1.0, (1.59551, 39.24)),
        (-109.71072, 0.15, None),
        (34.615, 3.688, (1.51823, 58.9)),
        (-214.81072, d29, None),
        (INF, 0.6, (1.54763, 54.99)),  # 30
        (INF, 0.81, None),
        (INF, 0.35, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.5, None),  # 35
        (INF, 0.7, (1.49784, 54.95)),
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12287467B2/example-17")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
