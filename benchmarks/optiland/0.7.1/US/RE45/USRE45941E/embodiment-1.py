"""USRE45941E/embodiment-1: miniature camera lens, 5 elements, 4.815 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.815 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.297, 0.55, (1.5247, 56.26)),  # 1: stop
    (8384.615, 0.411, None),
    (-6.17, 0.299, (1.6142, 25.58)),
    (8.586, 0.242, None),
    (2.383, 0.481, (1.5247, 56.26)),  # 5
    (3.46, 0.658, None),
    (-2.32, 0.815, (1.5094, 56)),
    (-1.502, 0.217, None),
    (2.288, 0.897, (1.5094, 56)),
    (1.274, 0.714, None),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.635, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.175, -5.423e-03, -2.923e-03, -1.511e-02, 2.424e-03, -1.233e-02, 3.275e-03, 4.002e-03),
    2: (0.0, 8.525e-03, -2.136e-02, -1.41e-02, -1.071e-02, 3.924e-03, 0.0, 0.0),
    3: (2.471, 1.427e-01, -1.124e-01, 5.307e-02, -1.649e-02, -1.541e-02, 1.183e-02, 0.0),
    4: (0.0, 9.163e-02, -4.267e-02, 9.557e-03, 1.336e-02, -1.497e-02, 5.154e-03, 0.0),
    5: (-7.218, -4.203e-02, -4.711e-03, -2.518e-03, 2.523e-03, 0.0, 0.0, 0.0),
    6: (-1.443, -4.458e-02, -3.915e-03, -4.687e-04, 4.421e-04, 0.0, 0.0, 0.0),
    7: (-0.455, 5.934e-02, -4.778e-02, 2.552e-02, -7.375e-03, 9.592e-04, 0.0, 0.0),
    8: (-0.645, 2.946e-02, -6.592e-03, -1.052e-03, 1.407e-03, -1.257e-04, 0.0, 0.0),
    9: (-3.909, -6.925e-02, 1.547e-02, -1.984e-03, 4.124e-05, 2.05e-05, -1.537e-06, -5.993e-09),
    10: (-3.515, -4.4e-02, 1.076e-02, -2.049e-03, 2.486e-04, -1.983e-05, 1.014e-06, -2.577e-08),
    12: (0.003924, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE45941E/embodiment-1")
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
