"""US8542448B2/table-13: miniature camera lens, 5 elements, 3.54 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.54 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (2.2433, 0.5733, (1.53339, 55.9)),
    (-7.8455, 0.1, None),
    (6.975, 0.4, (1.63351, 23.6)),
    (2.0147, 0.3087, None),  # 5
    (3.6294, 0.5681, (1.53339, 55.9)),
    (7.5787, 0.469, None),
    (-7.3637, 0.7167, (1.53339, 55.9)),
    (-1.094, 0.1109, None),
    (1.6311, 0.4198, (1.53339, 55.9)),  # 10
    (0.6189, 0.6, None),
    (INF, 0.145, (1.51633, 64.1)),
    (INF, 0.3715, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (1.7720806, -2.3641036e-02, 1.4927621e-01, -7.1565859e-01, 9.7207144e-01, 4.5904606e-01, -3.0316677e+00, 3.2852896e+00, -1.2135927e+00),
    3: (0.0, 3.8913017e-02, -4.5595655e-01, 1.1419873e+00, -1.9154282e+00, 2.6152276e+00, -2.8005733e+00, 1.7545604e+00, -4.6503584e-01),
    4: (0.0, 4.4296473e-02, -5.2458376e-01, 1.197106e+00, -2.0649909e+00, 3.613297e+00, -4.4626526e+00, 2.8861074e+00, -7.2135948e-01),
    5: (0.38480009, 4.020277e-02, -4.2499942e-01, 6.7157497e-01, -6.283608e-01, 7.4673518e-01, -8.4665884e-01, 4.9925851e-01, -1.0874836e-01),
    6: (-15.620956, -1.5894263e-02, 3.8324462e-02, -4.1306671e-01, 4.6850231e-01, 4.2660122e-01, -1.2739197e+00, 9.8846714e-01, -2.6676943e-01),
    7: (-339.84115, -2.3087158e-02, 2.2612397e-01, -5.9195364e-01, 3.5490601e-01, 3.1274643e-01, -5.5475594e-01, 2.8001305e-01, -4.8078653e-02),
    8: (16.520887, -5.5681968e-02, 4.0291092e-01, -7.1740409e-01, 3.9019588e-01, 1.0322945e-01, -2.6283585e-01, 1.5669014e-01, -3.8489935e-02),
    9: (-10.820266, -3.4179795e-01, 2.7834548e-01, -3.2233374e-02, -1.1294774e-01, -1.0452332e-02, 7.2809392e-02, -1.7222877e-02, -2.3783424e-03),
    10: (-6.9008151, -2.0822981e-01, -8.5522366e-02, 1.047529e-01, -1.8970985e-02, 1.1246068e-02, -1.1320593e-02, 3.7444503e-03, -4.115216e-04),
    11: (-3.9667786, 2.71294e-02, -2.9596668e-01, 2.6495454e-01, -4.6424645e-02, -6.5214631e-02, 4.6010466e-02, -1.2111947e-02, 1.1869086e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8542448B2/table-13")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
