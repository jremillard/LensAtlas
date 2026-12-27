"""US11971523B2/example-7: miniature camera lens, 8 elements, 4.32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3425, None),  # 1: stop
    (2.1683, 0.476, (1.54, 55.9)),
    (6.3575, 0.2762, None),
    (11.2898, 0.2, (1.7, 30.3)),
    (2.4269, 0.0808, None),  # 5
    (3.1846, 0.6905, (1.62, 60.3)),
    (-2.7799, 0.1, None),
    (20.1051, 0.2, (1.61, 61.2)),
    (6.5241, 0.3268, None),
    (37.27, 0.188, (1.7, 30.3)),  # 10
    (24.3114, 0.15, None),
    (10.7392, 0.3859, (1.75, 44.9)),
    (9.2451, 0.5958, None),
    (10.08, 0.4085, (1.54, 55.9)),
    (12.2349, 0.1487, None),  # 15
    (-4.096, 0.85, (1.72, 29.6)),
    (5.6483, 0.1427, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0132, -4.72e-03, 2.8166e-02, -1.2541e-01, 2.9298e-01, -4.2202e-01, 3.8032e-01, -2.0935e-01, 6.4618e-02, -8.62e-03),
    3: (6.6204, 9.096e-03, -6.881e-02, 2.3544e-01, -5.8251e-01, 8.9366e-01, -8.5235e-01, 4.9034e-01, -1.5485e-01, 2.0289e-02),
    4: (70.7188, -1.2034e-01, 4.4984e-02, -1.0832e-01, 2.084e-01, -2.772e-01, 2.4882e-01, -1.4517e-01, 4.924e-02, -7.47e-03),
    5: (-0.1431, -1.1619e-01, 5.204e-02, -3.831e-02, -4.038e-02, 1.1454e-01, -1.0793e-01, 5.4236e-02, -1.497e-02, 1.826e-03),
    6: (0.5281, -2.151e-02, 2.556e-02, -4.729e-02, 3.8909e-02, -4.523e-02, 5.3096e-02, -3.454e-02, 1.1363e-02, -1.55e-03),
    7: (0.2432, 2.2817e-02, -2.588e-02, 1.3575e-02, -8e-04, -5.48e-03, 5.857e-03, -2.36e-03, 7.01e-04, -1.8e-04),
    8: (-30.4308, 4.5746e-02, 2.7152e-02, -1.4358e-01, 2.437e-01, -2.9674e-01, 2.513e-01, -1.275e-01, 3.4401e-02, -3.8e-03),
    9: (-12.2598, -2.021e-02, 7.649e-02, -1.5827e-01, 2.2489e-01, -2.7793e-01, 2.4139e-01, -1.2771e-01, 3.7917e-02, -5.04e-03),
    10: (-80.0, -6.532e-02, -5.805e-02, 7.4371e-02, -7.32e-03, -2.77e-02, -1.875e-02, 4.1604e-02, -1.976e-02, 2.965e-03),
    11: (-77.1769, 3.3551e-02, -1.8646e-01, 2.2319e-01, -1.6522e-01, 1.2874e-01, -1.1816e-01, 7.719e-02, -2.692e-02, 3.83e-03),
    12: (19.2315, 4.5194e-02, -1.0727e-01, 4.0412e-02, 6.0131e-02, -1.3412e-01, 1.3092e-01, -7.311e-02, 2.2039e-02, -2.77e-03),
    13: (32.6174, -2.677e-02, -1.604e-02, -5.83e-03, 1.877e-02, -2.812e-02, 2.4543e-02, -1.246e-02, 3.342e-03, -3.7e-04),
    14: (31.3064, -1.0404e-01, -4e-02, -5.262e-02, 1.3582e-01, -1.462e-01, 9.2138e-02, -3.411e-02, 6.609e-03, -4.8e-04),
    15: (20.191, -7.08e-03, -6.721e-02, 4.5956e-02, -6.44e-03, -8.38e-03, 5.575e-03, -1.57e-03, 2.15e-04, -1.2e-05),
    16: (-1.4002, 4.55e-03, 1.2548e-02, 6.832e-03, -1.538e-02, 9.082e-03, -2.94e-03, 5.79e-04, -6.8e-05, 3.68e-06),
    17: (-8.6801, -4.535e-02, 2.5294e-02, -1.043e-02, 2.843e-03, -5.2e-04, 6.2e-05, -4.8e-06, 2.12e-07, -4.1e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-7")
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
