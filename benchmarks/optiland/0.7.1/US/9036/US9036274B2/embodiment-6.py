"""US9036274B2/embodiment-6: miniature camera lens, 5 elements, 2.25 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.25 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.138, None),  # 1: stop
    (1.104, 0.364, (1.535, 56.3)),
    (3.045, 0.104, None),
    (2.239, 0.22, (1.634, 23.8)),
    (1.393, 0.137, None),  # 5
    (-13.277, 0.459, (1.535, 56.3)),
    (-0.88, 0.166, None),
    (-0.477, 0.24, (1.614, 25.6)),
    (-0.654, 0.031, None),
    (0.824, 0.32, (1.535, 56.3)),  # 10
    (0.629, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.09522, 1.6757e-02, 5.8194e-01, -1.7628e+00, 3.6383e+00, -9.2056e-01, -3.7861e-01, -8.7456e-01),
    3: (-76.454, -1.7299e-01, 1.6672e-01, 6.9807e-01, -5.8876e+00, 4.3154e+00, -4.2399e+00, 0.0),
    4: (-36.17, -8.9992e-01, -3.0767e-01, 1.557e+00, -6.6527e+00, -3.9434e+00, 2.0224e+00, 0.0),
    5: (-3.2324, -7.7072e-01, 3.9234e-01, -2.7935e-01, -1.0855e+00, -2.2411e+00, 5.61e+00, 0.0),
    6: (-90.0, -1.5682e-01, -4.6353e-01, -5.7721e-05, 1.2118e+00, 1.0797e+00, -1.9151e+00, 0.0),
    7: (-0.11168, -1.8683e-01, 4.3304e-01, -7.846e-01, 9.8774e-01, 4.1051e+00, -1.5666e+00, 0.0),
    8: (-2.613, -4.0075e-01, -5.3401e-01, 1.8219e+00, -9.8102e-01, 1.6827e+00, 2.4086e+00, -4.7366e+00),
    9: (-0.84914, 6.2296e-01, -8.3557e-01, 3.2282e-01, 7.1473e-01, 1.6955e-01, -1.8946e-01, 1.4139e-01),
    10: (-7.4712, -5.0002e-01, 1.0264e-01, -1.2139e-01, 1.7179e-02, 1.1484e-01, 1.7433e-01, -1.4391e-01),
    11: (-4.6025, -3.4424e-01, 1.4975e-01, -6.5869e-02, 7.9187e-03, 3.9141e-03, 6.8404e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9036274B2/embodiment-6")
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
