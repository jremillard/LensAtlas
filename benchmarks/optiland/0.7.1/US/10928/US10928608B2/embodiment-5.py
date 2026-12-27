"""US10928608B2/embodiment-5: wide-angle lens, 6 elements, 3.8 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.8 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.838, 0.38, (1.839, 23.9)),  # 1
    (11.249, 0.034, None),
    (INF, 0.26, None),  # 3: stop
    (-21.286, 0.538, (1.544, 56)),
    (-1.903, -0.213, None),  # 5
    (INF, 0.25, None),
    (3.789, 0.235, (1.68, 18.8)),
    (2.394, 0.506, None),
    (16.722, 0.419, (1.559, 40.4)),
    (5.144, 0.647, None),  # 10
    (-6.04, 1.074, (1.544, 56)),
    (-1.031, 0.171, None),
    (2.275, 0.518, (1.614, 26)),
    (0.846, 1.0, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.526, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-43.685, -3.2307e-02, -4.6801e-03, -6.9106e-04, 2.548e-03, 4.9348e-05, 1.2439e-03, 0.0, 0.0, 0.0),
    2: (3.3415, -4.1536e-02, 6.5862e-03, -5.1408e-02, 1.5197e-01, -1.7644e-01, 9.4592e-02, 0.0, 0.0, 0.0),
    4: (-90.0, -4.4704e-02, -4.7197e-02, -4.3285e-02, 1.3288e-01, -1.7277e-01, 9.0222e-02, 0.0, 0.0, 0.0),
    5: (-0.19682, 3.267e-03, -1.7528e-01, 2.5111e-01, -2.4207e-01, 1.1614e-01, -2.5177e-02, 0.0, 0.0, 0.0),
    7: (-18.42, -6.1966e-02, -6.2174e-02, 3.3921e-02, 6.3846e-02, -1.1178e-01, 6.7598e-02, -1.5583e-02, 0.0, 0.0),
    8: (-23.517, 5.3032e-02, -1.9417e-01, 2.1013e-01, -1.3894e-01, 5.4975e-02, -1.0584e-02, 4.4243e-04, 0.0, 0.0),
    9: (83.99, -1.4292e-01, 8.8189e-02, -6.9998e-02, 3.2612e-02, -3.2042e-03, -1.3804e-03, 2.0912e-04, 0.0, 0.0),
    10: (-65.333, -8.2566e-02, 2.8921e-02, -1.9111e-02, 4.4991e-03, 1.8401e-04, -1.9992e-04, 1.4572e-05, 0.0, 0.0),
    11: (6.4436, -6.9961e-03, 2.1091e-02, -3.2439e-02, 3.4745e-02, -2.4782e-02, 1.0853e-02, -2.8801e-03, 4.331e-04, -2.823e-05),
    12: (-4.1797, -1.1882e-01, 1.1375e-01, -9.6791e-02, 6.1477e-02, -2.6669e-02, 7.7326e-03, -1.4719e-03, 1.704e-04, -9.0636e-06),
    13: (-0.88782, -9.0988e-02, 3.2903e-02, -1.474e-02, 5.6745e-03, -1.6671e-03, 3.3938e-04, -4.4092e-05, 3.251e-06, -1.0302e-07),
    14: (-3.6485, -2.6316e-02, 4.6125e-03, -5.2201e-04, -2.9825e-05, 2.1481e-05, -3.491e-06, 2.8661e-07, -1.2132e-08, 2.0992e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-5")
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
