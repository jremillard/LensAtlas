"""US8605368B2/embodiment-7: miniature camera lens, 5 elements, 2.85 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.035, None),  # 1: stop
    (1.2111, 0.604, (1.544, 55.9)),
    (-6.4977, 0.076, None),
    (-2.24098, 0.16, (1.65, 21.4)),
    (-5.94, 0.225, None),  # 5
    (-1.41566, 0.168, (1.544, 55.9)),
    (-2.50488, 0.151, None),
    (5.7471, 0.306, (1.544, 55.9)),
    (-2.71789, 0.369, None),
    (1.21625, 0.263, (1.544, 55.9)),  # 10
    (0.62804, 0.49, None),
    (INF, 0.147, (1.517, 64.2)),
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.47766, 7.22592e-02, 2.43614e-02, -4.8389e-01, 2.81667e-01, 0.0, 0.0, 0.0),
    3: (-40.2775, -2.92563e-01, -1.26228e-01, -1.85e-01, 5.75392e-01, 0.0, 0.0, 0.0),
    4: (1.0, -7.516e-02, 1.41878e-01, 2.40112e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, 5.04427e-02, 2.21758e-01, -2.34283e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-1.61053, -1.21739e-01, 1.0519e-01, 9.1745e-01, -3.47781e-01, 0.0, 0.0, 0.0),
    7: (1.0, -1.81685e-01, 2.51187e-01, 2.55834e-01, 6.13777e-01, 0.0, 0.0, 0.0),
    8: (-90.0, 4.00059e-01, -1.09268e+00, 1.3904e+00, -1.40769e+00, 4.27138e-01, 0.0, 0.0),
    9: (-24.4437, 4.52795e-01, -3.64434e-01, -3.81676e-03, -2.03864e-01, 4.55458e-01, -2.75279e-01, 5.194e-02),
    10: (-28.6495, -4.92987e-01, 4.01767e-01, -1.59621e-01, 3.88939e-02, -6.60454e-03, 4.79608e-04, 0.0),
    11: (-6.88697, -3.00141e-01, 2.06573e-01, -1.05375e-01, 2.35738e-02, -8.20237e-04, -2.88419e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605368B2/embodiment-7")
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
