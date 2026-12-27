"""US10437017B2/embodiment-6: miniature camera lens, 5 elements, 5.12 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.12 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.392, None),  # 1: stop
    (1.4, 0.768, (1.544, 55.9)),
    (-134.354, 0.079, None),
    (-42.958, 0.23, (1.614, 26)),
    (2.789, 0.417, None),  # 5
    (-5.456, 0.44, (1.671, 19.5)),
    (-6.173, 0.73, None),
    (2.814, 0.45, (1.511, 56.8)),
    (1.916, 0.423, None),
    (9.382, 0.81, (1.614, 26)),  # 10
    (6.121, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.337, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.27646, 1.5721e-02, 1.5042e-02, -5.5501e-03, 1.4527e-02, -2.1328e-03, 0.0, 0.0),
    3: (-99.0, 5.8999e-03, 1.1502e-01, -1.4808e-01, 1.3306e-01, -1.0092e-01, 0.0, 0.0),
    4: (-90.014, -3.9641e-02, 3.0801e-01, -4.7782e-01, 4.2875e-01, -2.3855e-01, 0.0, 0.0),
    5: (-9.851, 2.8832e-03, 3.9615e-01, -1.0076e+00, 2.0395e+00, -2.1965e+00, 1.006e+00, 0.0),
    6: (-47.37, -2.0451e-01, 1.8247e-01, -2.302e-01, 5.1184e-01, -4.7872e-01, 1.4821e-01, 0.0),
    7: (13.885, -1.4213e-01, 2.1966e-01, -2.9683e-01, 4.1033e-01, -2.5631e-01, 5.9349e-02, 0.0),
    8: (0.12999, -2.7016e-01, 1.1158e-01, -8.9483e-02, 6.7144e-02, -2.5716e-02, 4.862e-03, -3.7212e-04),
    9: (-9.4883, -1.1916e-01, 1.2467e-02, 6.0514e-03, -4.8221e-03, 2.2228e-03, -5.647e-04, 5.4197e-05),
    10: (9.4037, -1.0175e-01, 4.5359e-02, -1.3479e-02, 2.445e-03, -1.9832e-04, -9.5219e-06, 2.1277e-06),
    11: (-38.168, -6.5114e-02, 1.5908e-02, 2.9121e-03, -2.8334e-03, 7.0925e-04, -8.0659e-05, 3.5889e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10437017B2/embodiment-6")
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
