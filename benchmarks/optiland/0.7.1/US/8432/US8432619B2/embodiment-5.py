"""US8432619B2/embodiment-5: miniature camera lens, 6 elements, 5.56 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.56 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.7995, 1.3, (1.543, 56.5)),  # 1
    (-168.8039, 0.072, None),
    (1.84235, 0.344, (1.633, 23.4)),
    (1.03567, 0.433, None),
    (3.7001, 0.801, (1.543, 56.5)),  # 5
    (-2.29883, -0.083, None),
    (INF, 0.797, None),  # 7: stop
    (3.214, 0.313, (1.633, 23.4)),
    (2.19602, 0.389, None),
    (-7.1486, 0.55, (1.543, 56.5)),  # 10
    (-7.4508, 0.498, None),
    (-1.62522, 0.7, (1.535, 56.3)),
    (-3.1207, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.336, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.78207, -2.19812e-02, -4.61785e-03, 1.99133e-05, 3.27875e-04, -1.50194e-05, -3.7902e-06, 0.0),
    2: (20.7088, -4.37846e-02, 8.76649e-03, -8.60805e-04, 1.18858e-04, 0.0, 0.0, 0.0),
    3: (-0.0395486, -7.12648e-02, -4.90498e-03, 5.22638e-03, -1.03347e-02, 0.0, 0.0, 0.0),
    4: (0.106476, -1.383e-01, -7.84759e-02, 6.57157e-02, -1.03014e-01, 0.0, 0.0, 0.0),
    5: (2.55284, -3.13721e-02, -4.6313e-02, 1.86286e-01, -2.44232e-01, 1.6942e-01, 0.0, 0.0),
    6: (-2.40679, -1.0922e-01, 2.27852e-02, -1.71297e-02, 4.40879e-03, 0.0, 0.0, 0.0),
    8: (5.40005, -2.32848e-01, 1.04631e-02, -3.25399e-02, 6.7725e-02, -6.95135e-02, 2.67203e-02, 0.0),
    9: (0.547247, -1.71636e-01, 1.36403e-02, 3.38555e-02, -3.16638e-02, 1.39916e-02, -2.4881e-03, 0.0),
    10: (-1.19165, -1.48136e-02, -1.48872e-02, 6.85556e-03, 2.61209e-03, 1.11241e-03, -1.01343e-03, 8.84572e-05),
    11: (6.93312, -4.06792e-03, -2.67028e-02, 7.6604e-03, -2.17598e-04, 0.0, 0.0, 0.0),
    12: (-0.36228, 1.09658e-01, -1.77479e-02, 4.63129e-03, -3.48722e-04, -4.94294e-05, 0.0, 0.0),
    13: (-12.6944, -9.65406e-02, 2.46331e-02, 2.55174e-03, -2.06257e-03, 3.76375e-04, -3.33796e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432619B2/embodiment-5")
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
