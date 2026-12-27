"""US12197039B2/embodiment-4: miniature camera lens, 8 elements, 7.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7624, None),  # 1: stop
    (2.7568, 0.8557, (1.547, 56.1)),
    (7.9176, 0.0305, None),
    (6.5655, 0.2493, (1.68, 20.4)),
    (4.3014, 0.2969, None),  # 5
    (8.0309, 0.3772, (1.547, 56.1)),
    (12.5037, 0.3769, None),
    (-34.3281, 0.4507, (1.571, 37.3)),
    (-12.6491, 0.1898, None),
    (201.198, 0.3521, (1.68, 20.4)),  # 10
    (16.4083, 0.5926, None),
    (-302.3978, 0.5017, (1.571, 37.3)),
    (-10.5711, 0.8284, None),
    (6.9224, 0.7837, (1.547, 56.1)),
    (34.1625, 1.0366, None),  # 15
    (-3.5431, 0.6339, (1.537, 55.7)),
    (14.5558, 0.2047, None),
    (INF, 0.1171, (1.517, 64.2)),
    (INF, 0.6352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.9328e-04, 1.5639e-03, -1.0651e-03, 3.2894e-04, -4.2228e-05, -2.0933e-06, 5.7753e-07, -5.6276e-08, 0.0),
    3: (0.0, 6.4458e-03, -1.2888e-02, 8.3202e-03, -2.3673e-03, 2.7947e-04, -7.9507e-06, 0.0, 0.0, 0.0),
    4: (0.0, 7.3601e-03, -1.1435e-02, 6.4247e-03, -4.6362e-04, -5.2366e-04, 1.4688e-04, -1.0638e-05, 0.0, 0.0),
    5: (0.0, 6.3948e-03, -1.9223e-03, 4.1793e-04, 1.5271e-03, -9.325e-04, 2.3249e-04, -2.3605e-05, 0.0, 0.0),
    6: (14.1518, -4.0932e-03, 2.301e-03, -7.1486e-03, 9.361e-03, -6.8468e-03, 3.1721e-03, -8.8797e-04, 1.3948e-04, -9.5329e-06),
    7: (-6.195, -3.904e-04, -3.2668e-03, 2.4334e-03, -7.9829e-04, -5.5371e-04, 8.3936e-04, -3.8423e-04, 8.038e-05, -6.0234e-06),
    8: (0.0, -3.1624e-03, -1.3268e-02, 1.1889e-02, -1.2702e-02, 9.0709e-03, -4.4307e-03, 1.3856e-03, -2.4522e-04, 1.834e-05),
    9: (0.0, 8.3622e-03, -4.5591e-02, 6.5286e-02, -6.4448e-02, 4.0916e-02, -1.6822e-02, 4.3304e-03, -6.3264e-04, 3.9919e-05),
    10: (0.0, -1.2869e-02, -2.2115e-02, 2.9242e-02, -2.1208e-02, 9.7119e-03, -2.9125e-03, 5.6322e-04, -6.406e-05, 3.2295e-06),
    11: (0.0, -1.8869e-02, -3.0109e-03, 4.3537e-03, -1.7947e-03, 3.3044e-04, -8.0181e-06, -7.0221e-06, 1.0751e-06, -5.0221e-08),
    12: (0.0, -3.8943e-03, -3.0401e-03, -1.0156e-03, 1.5829e-03, -7.8738e-04, 2.114e-04, -3.2733e-05, 2.728e-06, -9.3819e-08),
    13: (0.0, -6.8171e-03, -3.5748e-03, 1.21e-03, -7.1212e-05, -5.7908e-05, 1.8152e-05, -2.3445e-06, 1.4496e-07, -3.5284e-09),
    14: (-0.5217, -7.0701e-03, -3.2524e-03, 4.0548e-04, 1.9945e-05, -9.1031e-06, 9.4249e-07, -4.7653e-08, 1.2125e-09, -1.2438e-11),
    15: (0.0, 7.3093e-03, -4.6519e-03, 5.713e-04, -1.2853e-05, -3.7784e-06, 4.4383e-07, -2.2292e-08, 5.5268e-10, -5.5051e-12),
    16: (-1.3392, 6.6425e-04, -1.5122e-03, 3.1953e-04, -2.8099e-05, 1.3797e-06, -4.0882e-08, 7.2763e-10, -7.1563e-12, 2.9747e-14),
    17: (0.0, -6.2218e-03, -1.4946e-04, 1.074e-04, -1.373e-05, 8.9506e-07, -3.3857e-08, 7.4986e-10, -8.993e-12, 4.4931e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12197039B2/embodiment-4")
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
