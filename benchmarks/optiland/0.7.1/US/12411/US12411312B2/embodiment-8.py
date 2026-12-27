"""US12411312B2/embodiment-8: miniature camera lens, 2 elements, 0.44 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.44 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.018, None),  # 1: stop
    (1.0307, 0.307, (1.634, 20.4)),
    (-0.2496, -0.073, None),
    (INF, 0.137, None),
    (-0.1692, 0.18, (1.634, 20.4)),  # 5
    (-0.209, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.18827, -3.0645e+01, 3.44554e+03, -2.59503e+05, 1.02321e+07, -2.09251e+08, 1.73138e+09, 0.0, 0.0, 0.0),
    3: (-1.1707, 4.74753e+00, -2.37851e+02, 3.91101e+03, -2.08278e+04, 3.60129e+04, -9.89319e+04, 0.0, 0.0, 0.0),
    5: (-1.96134, -1.4342e+01, 4.72978e+02, -1.75442e+04, 7.85398e+05, -1.77905e+07, 2.16179e+08, -1.39017e+09, 3.75209e+09, 0.0),
    6: (-7.39813, -6.8408e+01, 3.259e+03, -1.18639e+05, 3.16802e+06, -5.93494e+07, 7.63835e+08, -6.40382e+09, 3.12812e+10, -6.70174e+10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411312B2/embodiment-8")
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
