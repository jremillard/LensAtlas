"""US12386154B2/table-5: camera lens, 3 elements, 16 mm. Optiland 0.7.1.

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
    (8.0938, 1.4, (1.537, 55.7)),  # 1: stop
    (27.535, 0.3, None),
    (3.5912, 0.6, (1.546, 56)),
    (6.1365, 0.15, None),
    (3.7308, 0.5, (1.668, 20.4)),  # 5
    (2.5271, 1.0, None),
    (INF, 2.5, (1.519, 64.2)),
    (INF, 3.0, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 3.0, (1.519, 64.2)),  # 10
    (INF, 0.5, None),
    (INF, 3.0, (1.519, 64.2)),
    (INF, 2.5, (1.519, 64.2)),
    (INF, 0.5, None),
    (INF, 0.21, (1.519, 64.2)),  # 15
    (INF, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.0483, -1.51e-05, 1.16e-05, 2.55e-06, 3.65e-07, 1.7e-08, -1.05e-08, -4.26e-09, -7.5e-10, 1.1e-10),
    2: (1.66, -1.14e-05, 6.45e-06, 1.44e-06, -7.67e-08, -1.31e-07, -4.88e-08, -1.19e-08, -1.68e-09, 2.42e-10),
    3: (-0.00785, 6.94e-06, -2.42e-05, -8.36e-06, -1.78e-06, -2.74e-07, -2.5e-08, 7.92e-10, 2.57e-10, -5.23e-10),
    4: (-0.00421, 2.71e-05, 2.36e-05, 6.55e-06, 1.13e-06, 8.54e-08, -2.27e-08, -1e-08, -6.3e-10, 1.38e-09),
    5: (0.003, -8.95e-06, -1.4e-05, -5.49e-06, -1.64e-06, -4.49e-07, -1.24e-07, -3.26e-08, -5.04e-09, 2.54e-09),
    6: (-0.00973, -1.62e-06, -1.08e-04, -5.37e-05, -1.87e-05, -5.02e-06, -8.43e-07, 6.31e-08, 5.86e-08, -2.77e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12386154B2/table-5")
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
