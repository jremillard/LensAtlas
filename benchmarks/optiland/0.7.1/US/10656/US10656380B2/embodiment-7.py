"""US10656380B2/embodiment-7: wide-angle lens, 7 elements, 1.63 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.63 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (-69.662, 0.364, (1.669, 19.5)),  # 1
    (-17.351, 0.376, None),
    (INF, 0.015, None),  # 3: stop
    (12.42, 0.393, (1.544, 56)),
    (-1.823, 0.035, None),  # 5
    (-3.912, 0.2, (1.614, 26)),
    (-12.659, 0.076, None),
    (-7.051, 0.311, (1.544, 56)),
    (2.168, 0.069, None),
    (1.872, 0.67, (1.544, 56)),  # 10
    (-0.66, 0.035, None),
    (-1.716, 0.2, (1.669, 19.5)),
    (-7.193, 0.054, None),
    (0.585, 0.266, (1.544, 56)),
    (0.377, 0.5, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.151, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-77.835, 1.1541e-01, -2.8682e-02, 6.9104e-03, 2.4623e-03, 0.0, 0.0, 0.0),
    2: (-90.0, 2.0691e-01, -1.2096e-01, 7.565e-02, -3.4412e-03, 0.0, 0.0, 0.0),
    4: (-45.499, -1.9649e-01, 2.0821e+00, -3.2339e+01, 1.9215e+02, -4.9703e+02, 0.0, 0.0),
    5: (-7.0638, -9.2569e-01, 4.1639e+00, -4.2375e+01, 1.4555e+02, -2.1537e+02, 0.0, 0.0),
    6: (-38.47, -6.5684e-01, 3.3676e+00, -3.905e+01, 1.201e+02, -1.6726e+02, 0.0, 0.0),
    7: (-90.0, -1.9086e-01, 1.0295e+00, -7.0457e+00, 1.4395e+01, -1.0493e+01, 0.0, 0.0),
    8: (-8.7525, -5.7811e-01, 2.7543e-01, 2.1262e+00, -3.4974e+00, 1.6517e+00, 1.9817e-01, 0.0),
    9: (-29.896, -1.1295e+00, 4.1793e+00, -1.5372e+01, 2.9527e+01, -2.5077e+01, 2.7908e+00, 5.152e+00),
    10: (-50.703, -3.4814e-01, 7.8292e-01, -3.9861e+00, 8.8468e+00, -8.4173e+00, 2.7545e+00, 0.0),
    11: (-1.9948, -4.2946e-01, 2.2319e+00, -8.24e+00, 1.6894e+01, -1.8754e+01, 1.0741e+01, -2.4888e+00),
    12: (-2.0946, 7.937e-01, -1.4987e+00, 2.0576e+00, -1.902e+00, 9.0271e-01, -1.752e-01, 5.9888e-03),
    13: (-66.514, 6.4087e-01, -8.1679e-01, 5.1311e-01, -2.0726e-01, 5.5738e-02, -9.0282e-03, 6.5831e-04),
    14: (-5.0582, -1.6754e-01, -1.6091e-01, 2.2026e-01, -1.0102e-01, 2.3672e-02, -2.8599e-03, 1.4066e-04),
    15: (-2.6518, -3.0416e-01, 1.9775e-01, -9.247e-02, 2.0536e-02, -3.7109e-04, -4.8428e-04, 4.748e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656380B2/embodiment-7")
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
