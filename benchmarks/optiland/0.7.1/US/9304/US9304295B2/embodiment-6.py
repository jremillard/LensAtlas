"""US9304295B2/embodiment-6: miniature camera lens, 6 elements, 6.17 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.17 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.739, 0.286, (1.632, 23.4)),  # 1
    (3.752, 0.125, None),
    (INF, 0.06, None),  # 3: stop
    (2.771, 0.796, (1.544, 55.9)),
    (7.198, 0.394, None),  # 5
    (2.825, 0.587, (1.544, 55.9)),
    (14.65, 0.585, None),
    (-2.748, 0.747, (1.639, 23.5)),
    (-5.077, 0.06, None),
    (3.445, 0.28, (1.64, 23.3)),  # 10
    (3.299, 0.967, None),
    (3.179, 1.372, (1.535, 56.3)),
    (2.564, 0.85, None),
    (INF, 0.34, (1.517, 64.2)),
    (INF, 0.641, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-48.693, -1.7748e-02, 7.5643e-03, -1.0975e-02, 4.0326e-03, -5.0452e-04, 0.0, 0.0),
    2: (-2.8332, -7.7807e-02, 7.3853e-02, -5.6385e-02, 2.0937e-02, -3.098e-03, 0.0, 0.0),
    4: (0.36161, -5.8234e-02, 5.9032e-02, -4.0725e-02, 1.5638e-02, -3.3088e-03, 2.683e-04, 0.0),
    5: (14.291, -6.5405e-02, 1.2874e-02, 3.8179e-03, -5.811e-03, 1.9526e-03, -2.5728e-04, 0.0),
    6: (0.61229, -3.9127e-02, 1.3873e-03, -1.0536e-03, 6.1985e-05, -4.9553e-04, 1.1935e-04, 0.0),
    7: (2.5985, 3.3156e-03, -5.0504e-03, 2.4178e-03, -1.187e-03, -1.9033e-05, 3.9995e-05, 0.0),
    8: (-0.2345, -3.1635e-02, 9.8804e-03, 1.0079e-02, -7.0563e-03, 1.7474e-03, -1.4967e-04, 0.0),
    9: (1.2295, -5.6067e-02, 2.6284e-02, -5.3457e-03, 6.7156e-04, -1.2543e-04, 2.2599e-05, 0.0),
    10: (-9.8846, 5.5145e-03, -1.1263e-02, 2.3759e-03, -2.8505e-04, -9.0074e-06, 1.6753e-06, 0.0),
    11: (-9.9985, 2.8886e-02, -2.3548e-02, 7.2924e-03, -1.459e-03, 1.7611e-04, -1.1655e-05, 3.4304e-07),
    12: (-9.8432, -2.8491e-02, 1.688e-03, 1.6134e-04, -8.4934e-05, 8.4413e-06, -1.0805e-07, -7.889e-09),
    13: (-0.91737, -4.343e-02, 7.1816e-03, -1.0398e-03, 1.0506e-04, -6.9781e-06, 2.6851e-07, -4.5114e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9304295B2/embodiment-6")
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
