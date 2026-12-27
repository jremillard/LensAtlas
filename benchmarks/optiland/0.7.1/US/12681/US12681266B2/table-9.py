"""US12681266B2/table-9: camera lens, 3 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (6.843, 2.646, (1.459, 90.2)),
    (-82.1055, 3.752, None),
    (-4.9166, 1.155, (1.639, 23.5)),
    (-49.5389, 0.343, None),  # 5
    (112.7187, 1.323, (1.661, 20.4)),
    (-11.2769, 0.575, None),
    (INF, 0.21, (1.518, 64.2)),
    (INF, 14.496, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (2.139, 4.117e-03, 2.203e-04, 4.423e-05, -1.226e-06, -3.83e-07, 1.32e-07, 2.687e-08, -1.996e-09, 4.672e-10),
    5: (0.0, -2.629e-04, -1.703e-05, 1.888e-05, 1.99e-06, 1.631e-07, 1.137e-07, 7.319e-08, 0.0, 0.0),
    6: (0.0, 8.107e-04, 1.663e-04, -1.091e-04, 3.54e-05, -4.746e-06, 8.162e-07, -3.187e-09, -2.132e-09, -8.327e-11),
    7: (-19.3, 3.976e-04, 2.564e-04, -8.718e-05, 2.624e-05, -4.965e-06, 7.533e-07, -3.884e-08, 1.293e-10, 4.167e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681266B2/table-9")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 7, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
