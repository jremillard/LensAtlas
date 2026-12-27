"""US8514500B2/embodiment-5: miniature camera lens, 5 elements, 4.3 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.3 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.45597, 0.557, (1.544, 55.9)),  # 1
    (67.6726, -0.031, None),
    (INF, 0.101, None),  # 3: stop
    (-70.6554, 0.25, (1.607, 26.6)),
    (5.2804, 0.762, None),  # 5
    (-0.70705, 0.25, (1.607, 26.6)),
    (-0.8963, 0.05, None),
    (1.45891, 0.403, (1.544, 55.9)),
    (1.25508, 0.21, None),
    (9.8532, 1.244, (1.535, 56.3)),  # 10
    (-16.3399, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.474, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.03171, 1.28379e-02, -4.32973e-02, -9.5509e-03, -1.54379e-01, 9.50216e-02, -1.70697e-01, 1.23391e-01),
    2: (-30.0, -1.84331e-01, 2.6284e-02, 5.19834e-02, -5.70948e-02, -1.88567e-02, -1.16027e-01, 1.51574e-01),
    4: (2.0, -6.06882e-02, 1.91746e-01, 7.80026e-02, -6.13299e-02, 1.85947e-02, 8.16199e-02, -2.182e-02),
    5: (-43.7322, 1.30378e-01, 1.03269e-01, 1.2513e-01, -2.62965e-01, 1.95358e-01, 2.66116e-01, -9.75142e-02),
    6: (-3.71154, -4.91334e-01, 4.15264e-01, 7.68367e-02, -1.17416e-01, -2.73763e-01, 6.35403e-01, -5.05161e-01),
    7: (-1.67013, -5.77987e-02, 5.53077e-03, 1.34293e-01, 7.96803e-02, -6.08277e-02, -6.59074e-02, 3.63124e-02),
    8: (-13.5873, -1.10712e-01, 2.40391e-02, -7.81087e-03, 1.01124e-03, 1.77092e-04, 7.84587e-06, 0.0),
    9: (-6.17979, -7.33291e-02, 2.29828e-02, -7.21344e-03, 1.08855e-03, 3.19339e-05, -3.47206e-05, 0.0),
    10: (-1.0, -1.49206e-02, 4.46832e-03, -3.17673e-04, -5.68749e-05, -9.43226e-07, 0.0, 0.0),
    11: (-1.0, -2.09256e-02, -4.74255e-04, 7.38416e-04, -1.60642e-05, -9.57023e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-5")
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
