"""US12386154B2/table-7: camera lens, 3 elements, 16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.2689, 1.4, (1.537, 55.7)),  # 1: stop
    (35.4841, 0.3, None),
    (3.5988, 0.6, (1.546, 56)),
    (5.875, 0.15, None),
    (3.7972, 0.5, (1.668, 20.4)),  # 5
    (2.5753, 1.0, None),
    (INF, 2.5, (1.519, 64.2)),
    (INF, 5.0, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 5.0, (1.519, 64.2)),  # 10
    (INF, 2.5, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.21, (1.519, 64.2)),
    (INF, 0.097, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.00364, -2.95e-06, 5.35e-06, 1.6e-06, 3.26e-07, 4.7e-08, 2.66e-09, -1.09e-09, -4.79e-10, -9.72e-11),
    2: (0.174, -3.24e-07, 5.96e-06, 1.5e-06, 1.69e-07, -1.79e-08, -1.64e-08, -5.8e-09, -1.5e-09, -2.87e-10),
    3: (-0.00516, -1.28e-06, -1.45e-05, -5.1e-06, -1.19e-06, -2.21e-07, -3.17e-08, -2.57e-09, 3.03e-10, 1.6e-10),
    4: (0.0513, 2.3e-05, 1.47e-05, 4.68e-06, 1.07e-06, 1.89e-07, 2.41e-08, 9.61e-10, -5.06e-10, -1.29e-10),
    5: (-0.000675, 5.64e-07, -2.29e-06, -1.82e-06, -6.97e-07, -2.35e-07, -8.17e-08, -2.87e-08, -9.24e-09, -2.24e-09),
    6: (-0.00707, -1.07e-05, -7.07e-05, -3.4e-05, -1.25e-05, -3.84e-06, -9.47e-07, -1.53e-07, -5.21e-09, -9.11e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12386154B2/table-7")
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
# From surface 6, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[5:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
