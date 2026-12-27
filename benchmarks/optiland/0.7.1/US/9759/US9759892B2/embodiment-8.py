"""US9759892B2/embodiment-8: wide-angle lens, 5 elements, 2.77 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.77 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.665, 0.92, (1.691, 54.7)),  # 1
    (2.621, 2.58, None),
    (-4.28, 3.2, (1.564, 36.4)),
    (-2.447, 0.876, None),
    (-13.445, 0.754, (1.55, 42.4)),  # 5
    (-11.539, 0.081, None),
    (INF, 0.961, None),  # 7: stop
    (8.935, 3.0, (1.544, 55.9)),
    (-1.595, 2.483, (1.661, 20.4)),
    (-4.601, 1.0, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.345, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.9067, -7.6119e-03, 3.8865e-04, 5.0878e-05, -6.2972e-06),
    4: (-3.8612, -4.7067e-03, 6.91e-04, -4.1142e-05, 1.4761e-06),
    5: (-1.0, 3.2822e-02, -1.1376e-02, 2.5716e-03, -3.704e-04),
    6: (-1.0, -3.6424e-03, -3.7993e-03, 9.3628e-04, -1.6201e-04),
    8: (-15.804, -7.7643e-03, -3.0492e-04, 4.2796e-05, -2.5766e-05),
    9: (-0.71928, -1.0359e-02, 2.3742e-03, -8.2397e-04, 2.3848e-04),
    10: (-0.37607, 7.0949e-05, 1.4689e-04, -7.8029e-06, 1.034e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759892B2/embodiment-8")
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
