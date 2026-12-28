"""US12210143B2/embodiment-1: zoom lens, 5 elements, 10.08 to 19.98 mm, f/3.11 to 5.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d8, d12
    1: (10.08, 3.11, 7.331, 2.93, 0.962),
    2: (15.0, 4.56, 4.524, 1.269, 5.43),
    3: (19.98, 5.97, 1.029, 0.434, 9.76),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-5.23252, 3.07078e-03, -1.7161e-03, 2.59661e-04, -4.47327e-05, 6.33579e-06, -4.74735e-07, 1.35387e-08, 0.0),
    3: (-0.830766, 9.68803e-03, -5.24744e-03, 7.13188e-04, -2.69808e-05, -3.46717e-06, 4.6611e-07, -2.30524e-08, 4.72431e-10),
    4: (3.53504, 1.64692e-02, -5.16848e-03, 6.19484e-04, -2.37088e-05, 2.42187e-06, -1.27349e-06, 1.55905e-07, -5.76091e-09),
    5: (-0.58922, 8.18397e-03, -1.33631e-03, -3.07754e-04, 1.81532e-04, -3.98512e-05, 3.97622e-06, -1.48319e-07, 0.0),
    7: (-0.452867, -7.41015e-05, 1.22526e-04, -2.73497e-05, -9.62492e-07, 3.06583e-07, 0.0, 0.0, 0.0),
    8: (0.0, 1.45636e-03, -1.71816e-04, 3.18098e-05, 3.93051e-05, -1.29833e-05, 0.0, 0.0, 0.0),
    9: (-1.69656, 1.22231e-02, -1.80384e-03, -1.14005e-04, 5.77953e-04, -1.98114e-04, 1.825e-05, 0.0, 0.0),
    10: (-1.80583, 2.70114e-02, -1.973e-02, 4.84403e-03, 2.24306e-03, -9.2733e-04, 7.98435e-05, 0.0, 0.0),
    11: (0.0, 7.79151e-03, -2.23064e-02, 3.93037e-03, 4.75058e-03, -2.11079e-03, 3.22273e-04, -1.95413e-05, 0.0),
    12: (-10.9213, -4.10824e-03, -8.89551e-05, -2.75264e-04, 2.31002e-04, -3.28638e-05, -2.75729e-06, 5.81412e-07, 0.0),
}  # fmt: skip


def rows(d5, d8, d12):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (INF, -0.325, None),  # 1
        (5.6062, 0.803, (1.545, 56.1)),
        (10.4454, 0.397, None),
        (8.1886, 0.6, (1.566, 37.4)),
        (4.304, d5, None),  # 5
        (INF, -0.192, None),  # 6: stop
        (5.3914, 2.5, (1.589, 61.2)),
        (-11.8246, d8, None),
        (-6.265, 1.5, (1.686, 18.4)),
        (-6.6999, 0.057, None),  # 10
        (-39.0733, 1.49, (1.544, 56)),
        (4.6915, d12, None),
        (INF, 0.21, (1.517, 64.2)),
        (INF, 0.6, None),
    ]


ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210143B2/embodiment-1")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
for number, front in ELEMENTS.items():
    radius, thickness, _ = table[front]  # the rear surface, with air behind it
    pair = [table[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
