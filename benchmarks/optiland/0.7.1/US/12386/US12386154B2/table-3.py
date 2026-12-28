"""US12386154B2/table-3: camera lens, 4 elements, 18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 18 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.1155, 1.4, (1.537, 55.7)),  # 1: stop
    (6680.474, 0.3, None),
    (137.211, 0.6, (1.668, 20.4)),
    (253.331, 0.2, None),
    (5.0441, 0.6, (1.546, 56)),  # 5
    (7.5884, 0.15, None),
    (7.4045, 0.5, (1.62, 25.9)),
    (3.2403, 1.0, None),
    (INF, 2.5, (1.519, 64.2)),
    (INF, 5.0, (1.519, 64.2)),  # 10
    (INF, 0.5, None),
    (INF, 5.0, (1.519, 64.2)),
    (INF, 2.5, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.21, (1.519, 64.2)),  # 15
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.121, -8.37e-05, 1.09e-06, 2.61e-07, -1.45e-08, -8.59e-09, -1.65e-09, -2.35e-10, -3.14e-11, -5.15e-12),
    2: (569000.0, 3.53e-05, -2.35e-06, -8.66e-07, -1.58e-07, -2.62e-08, -4.25e-09, -6.45e-10, -7.84e-11, -2.74e-12),
    3: (-6040.0, -4.45e-05, -2.53e-06, 2.12e-07, 8.12e-08, 1.63e-08, 2.66e-09, 3.37e-10, 1.33e-11, -1.17e-11),
    4: (716.0, 5.35e-05, 8.37e-06, 7.06e-07, 6.3e-08, 8.77e-09, 1.79e-09, 3.72e-10, 6.49e-11, 7.42e-12),
    5: (-0.0747, -9.19e-05, -2.72e-05, -3.4e-06, -4.37e-07, -6.87e-08, -1.24e-08, -2.15e-09, -2.8e-10, 2e-12),
    6: (-0.142, -4.4e-05, 1.54e-05, 1.67e-06, 1.64e-07, 3.27e-08, 8.11e-09, 1.07e-09, -3.02e-10, -2.91e-10),
    7: (0.141, 8.25e-05, -1.23e-05, -1.34e-06, -1.48e-07, -4.35e-08, -1.34e-08, -2.57e-09, -7.57e-12, 2.38e-10),
    8: (-0.0975, -5.58e-04, -5.44e-05, -1.56e-05, -3.94e-06, -7.51e-07, -1.01e-07, 7.35e-10, 2.8e-09, 1.05e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12386154B2/table-3")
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
# From surface 8, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[7:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
