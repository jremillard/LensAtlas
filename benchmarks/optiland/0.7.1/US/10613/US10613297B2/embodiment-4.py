"""US10613297B2/embodiment-4: miniature camera lens, 6 elements, 4.35 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.35 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.287, None),  # 1: stop
    (1.887, 0.554, (1.545, 56.1)),
    (21.557, 0.172, None),
    (-13.278, 0.24, (1.614, 26)),
    (6.882, 0.277, None),  # 5
    (16.089, 1.046, (1.614, 26)),
    (6.217, 0.093, None),
    (26.02, 0.84, (1.545, 56.1)),
    (-2.154, 0.123, None),
    (6.987, 0.338, (1.614, 26)),  # 10
    (6.54, 0.849, None),
    (-16.603, 0.301, (1.534, 55.9)),
    (2.244, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.391, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.036385, -4.4972e-04, 6.4481e-03, -1.1268e-02, 1.7942e-02, -8.3173e-03, -3.8138e-03, 0.0),
    3: (85.254, -5.1461e-02, 2.1523e-02, 1.1187e-01, -2.0484e-01, 1.2031e-01, -2.7937e-02, 0.0),
    4: (-90.0, -1.6507e-01, 3.7792e-01, -4.143e-01, 2.8357e-01, -1.7166e-01, 6.1227e-02, 0.0),
    5: (-89.799, -1.2968e-01, 3.213e-01, -2.9464e-01, 8.654e-02, -1.9852e-03, -1.6155e-03, -5.8102e-10),
    6: (83.881, -1.2421e-01, 4.082e-02, 1.1722e-02, -6.1477e-02, 1.2925e-02, 7.528e-03, -1.0773e-02),
    7: (-90.0, 4.0849e-02, -2.2797e-01, 2.6462e-01, -1.5365e-01, 4.8302e-02, -8.765e-03, 8.7843e-04),
    8: (2.6067, 8.1922e-02, -2.9889e-01, 3.2746e-01, -1.7105e-01, 4.4042e-02, -4.4836e-03, 0.0),
    9: (-0.74555, 2.2823e-03, -6.5992e-02, 1.0458e-01, -7.8467e-02, 3.1922e-02, -6.3688e-03, 4.8014e-04),
    10: (11.02, -1.2808e-01, 7.5606e-02, -2.2091e-02, -9.1784e-03, 5.173e-03, -6.0917e-04, 0.0),
    11: (6.3982, -9.5347e-02, 9.7692e-02, -6.473e-02, 2.1771e-02, -3.9419e-03, 3.7723e-04, -1.5332e-05),
    12: (-5.3252, -1.4978e-01, 7.0834e-02, -2.395e-02, 6.5024e-03, -1.2056e-03, 1.2546e-04, -5.3651e-06),
    13: (-0.42329, -1.3703e-01, 4.9296e-02, -1.5508e-02, 3.2759e-03, -4.2854e-04, 3.096e-05, -9.6448e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-4")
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
