"""US12287467B2/example-5: zoom lens, 16 elements, 18.55 to 193.87 mm, f/3.61 to 6.5. Optiland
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
    1: (18.55, 3.61, 0.8, 24.6988, 1.4592, 13.1127, 9.1952),
    2: (52.64, 4.91, 27.215, 9.2284, 4.3378, 10.2341, 25.9853),
    3: (193.87, 6.5, 60.6934, 1.5544, 1.4972, 13.0747, 48.3649),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -1.6184009e-20, -1.5319076e-05, -5.4172205e-07, 8.1953726e-08, 3.5909968e-09, -7.7954286e-10, 5.2853346e-12, 8.941492e-13),
    7: (0.0, 0.0, -9.7349545e-06, -1.2730723e-06, 8.6237245e-08, 5.8416652e-09, -1.4452881e-10, -4.3272424e-11, -1.0366092e-12),
    11: (0.0, 0.0, 1.282203e-04, -1.6983419e-05, -8.5635745e-07, 3.4546024e-07, -7.6353704e-09, -1.8440512e-09, 8.3987485e-11),
    12: (0.0, 0.0, 8.0087777e-05, -1.5045569e-05, -9.7459339e-07, 3.045213e-07, -3.9691454e-09, -1.8515267e-09, 6.804525e-11),
    14: (0.0, 4.3368087e-20, -3.0526978e-05, 5.1014873e-06, -8.3498034e-07, 5.1321099e-10, 1.2306918e-08, -4.957699e-10, -1.2332562e-10),
    15: (0.0, -2.1684043e-20, 3.6617953e-05, 2.7900679e-06, -2.1151195e-08, 4.3216964e-09, 3.1473766e-09, -4.4032016e-10, -6.2258688e-11),
    21: (0.0, 1.3877788e-18, -3.5427977e-05, -2.4000847e-05, 1.0271931e-05, -2.5020401e-06, 3.7204627e-07, -3.1661988e-08, 1.091298e-09),
    22: (0.0, 1.3877788e-18, 4.5886324e-05, -1.9075554e-05, 7.0695998e-06, -1.6671658e-06, 2.5515206e-07, -2.2767335e-08, 8.1373249e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (80.40248, 1.7, (1.72151, 29.23)),  # 1
        (50.65252, 7.499, (1.55032, 75.5)),
        (529.94837, 0.15, None),
        (76.17836, 3.654, (1.618, 63.33)),
        (199.73213, d5, None),  # 5
        (32.47548, 1.6, (1.80625, 40.91)),
        (10.75272, 6.961, None),
        (-66.93738, 0.71, (1.8515, 40.78)),
        (78.57459, 4.014, (1.89286, 20.36)),
        (-26.77509, 0.799, None),  # 10
        (-18.4363, 0.7, (1.854, 40.38)),
        (-92.31998, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.25675, 5.213, (1.58313, 59.38)),
        (-69.47115, 0.215, None),  # 15
        (45.5966, 4.591, (1.48749, 70.24)),
        (-15.97605, 0.15, None),
        (-23.41498, 0.6, (1.762, 40.1)),
        (11.78349, 3.01, (1.497, 81.54)),
        (25.12439, 2.0, None),  # 20
        (16.38269, 4.986, (1.4971, 81.56)),
        (-21.89142, d22, None),
        (611.0144, 2.0, (1.85026, 32.27)),
        (-35.3058, 0.61, (1.618, 63.33)),
        (15.9095, d25, None),  # 25
        (-26.43627, 1.0, (1.59551, 39.24)),
        (-158.96949, 0.15, None),
        (38.16559, 4.406, (1.51823, 58.9)),
        (-74.35123, d29, None),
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
    lens = Optic("US12287467B2/example-5")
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
