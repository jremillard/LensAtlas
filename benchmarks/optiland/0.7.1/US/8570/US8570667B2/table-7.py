"""US8570667B2/table-7: miniature camera lens, 3 elements, 4.26 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.321, None),  # 1: stop
    (-5.2001, 1.029, (1.522, 52.2)),
    (-1.2756, 0.967, None),
    (-0.50797, 0.345, (1.632, 23.4)),
    (-1.02095, 0.133, None),  # 5
    (1.7998, 1.352, (1.53, 55.8)),
    (-13.054, 1.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -8.30222e-02, -1.38442e-01, 1.3849e-01, -6.39086e-02, -5.54156e-01, 6.03165e-01, 0.0),
    3: (-0.47438, -1.88304e-02, -3.54292e-02, 1.28641e-02, 2.60823e-02, -2.53983e-02, -1.48256e-02, 1.41078e-02),
    4: (-1.80465, -1.88485e-02, 5.61154e-02, 2.05086e-03, -6.30718e-03, 1.14347e-03, -4.55778e-05, 0.0),
    5: (-2.89347, -9.74934e-03, 2.08438e-02, -4.82199e-03, 1.1879e-04, 5.02639e-04, -6.80252e-05, 0.0),
    6: (-11.7986, 1.66782e-02, -6.93189e-04, -7.12093e-04, 4.52054e-05, 1.62796e-05, -2.00247e-06, 0.0),
    7: (-1.0, 4.11951e-02, -2.63155e-03, -4.19446e-04, -1.20012e-04, 4.67463e-05, -3.65591e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8570667B2/table-7")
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
