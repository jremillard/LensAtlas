"""US9835831B2/table-3: miniature camera lens, 7 elements, 7.016 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.016 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.30999265, 6.69, (1.65, 21.4)),  # 1
    (89.51805989, 2.123, None),
    (265.9237017, 3.507, (1.55, 56.5)),
    (5.817261412, 18.739, None),
    (INF, -0.307, None),  # 5: stop
    (26.13658896, 2.057, (1.565, 58)),
    (-21.98589916, 0.945, None),
    (17.96887411, 5.893, (1.565, 58)),
    (-20.55243477, 1.029, None),
    (-18.88228376, 1.448, (1.632, 23.4)),  # 10
    (10.83179833, 1.595, None),
    (10.31720295, 3.747, (1.565, 58)),
    (-38.56121899, 4.786, None),
    (11.26133857, 6.137, (1.565, 58)),
    (14.18372014, 0.8, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3345583, 1.747694e-06, -5.93348e-09, -1.796e-11, 1e-14),
    2: (21.21547, 1.511633e-06, -9.42374e-09, -6.599e-11, -1e-14),
    3: (-7.965458, 4.224255e-06, -5.125456e-08, -8.886e-11, 4.7e-13),
    4: (-0.6166041, 4.978518e-05, -5.834523e-07, -9.17941e-09, -3.6177e-10),
    6: (8.354258, -1.085617e-04, -6.301166e-07, -1.434333e-08, -4.9218e-10),
    7: (1.087213, -4.608874e-05, 1.153742e-06, -3.424057e-08, -3.117e-11),
    8: (-5.968652, 5.219771e-05, -9.195493e-07, -1.447981e-08, 2.114e-11),
    9: (-45.21029, -3.911505e-04, -3.278629e-06, 7.548049e-08, -4.0677e-10),
    10: (-2.570506, -1.441251e-04, -2.643422e-06, 2.104616e-08, 6.022e-10),
    11: (-15.06173, 4.381816e-05, 6.365011e-06, -1.895473e-07, 1.61075e-09),
    12: (-8.958277, -1.032315e-04, -8.750348e-07, 1.276907e-08, -1.3399e-09),
    13: (13.36178, -2.563268e-04, 3.153044e-06, -4.297162e-08, -3.6344e-10),
    14: (-4.018327, -1.525988e-04, -2.789229e-06, -3.954829e-08, -2.6067e-10),
    15: (-7.068737, -7.18158e-04, -1.462955e-06, 6.996885e-08, -4.2987e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835831B2/table-3")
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
