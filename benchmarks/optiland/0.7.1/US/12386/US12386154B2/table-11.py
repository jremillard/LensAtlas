"""US12386154B2/table-11: camera lens, 4 elements, 18 mm. Optiland 0.7.1.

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
    (6.5295, 1.4, (1.537, 55.7)),  # 1: stop
    (71.2541, 0.3, None),
    (33.5535, 0.6, (1.668, 20.4)),
    (36.8741, 0.2, None),
    (15.2751, 0.6, (1.546, 56)),  # 5
    (38.068, 0.15, None),
    (5.7571, 0.5, (1.668, 20.4)),
    (3.7105, 1.0, None),
    (INF, 2.0, (1.519, 64.2)),
    (INF, 3.111, (1.519, 64.2)),  # 10
    (INF, 2.9, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 2.9, (1.519, 64.2)),
    (INF, 3.8, (1.519, 64.2)),
    (INF, 2.44, (1.519, 64.2)),  # 15
    (INF, 0.3, None),
    (INF, 0.21, (1.519, 64.2)),
    (INF, 0.096, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.248, -1.73e-04, -5.53e-06, 2.41e-08, 1.2e-08, -2.96e-09, -1.13e-09, -1.85e-10, -8.75e-12, 5.82e-12),
    2: (-99.0, 7.97e-05, -3.86e-07, -4.04e-07, -6.08e-08, -6.02e-09, -2.54e-10, 7.9e-11, 3.67e-11, 1.2e-11),
    3: (-99.0, -6.5e-05, -1.79e-06, 8.54e-08, 5.37e-08, 1.32e-08, 2.52e-09, 3.7e-10, 2.27e-11, -1.12e-11),
    4: (-99.0, 4.54e-05, 3.17e-06, 5.13e-07, 6.01e-08, 3.68e-09, -5.61e-10, -2.71e-10, -6.11e-11, -7.36e-12),
    5: (1.05, 2.93e-05, 5.38e-06, 1.55e-07, 9.56e-09, 6.85e-09, 2.24e-09, 5.21e-10, 1.08e-10, 2.39e-11),
    6: (-99.0, -7.44e-05, -7.12e-06, 1.93e-07, 8.31e-08, 8.13e-09, -1.56e-10, -3.15e-10, -1.51e-10, -7.23e-11),
    7: (0.179, -7.87e-07, -7.08e-06, -3.07e-06, -6.91e-07, -1.42e-07, -3.09e-08, -7.32e-09, -1.8e-09, -4.33e-10),
    8: (-0.0364, -6.69e-05, -1.8e-05, -3.26e-06, -1.19e-06, -3.9e-07, -1.03e-07, -1.67e-08, -3.82e-09, -1.09e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12386154B2/table-11")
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
