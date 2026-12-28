"""US12386154B2/table-9: camera lens, 4 elements, 18 mm. Optiland 0.7.1.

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
    (6.5602, 1.4, (1.537, 55.7)),  # 1: stop
    (79.3679, 0.3, None),
    (97.9657, 0.6, (1.668, 20.4)),
    (1122.997, 0.2, None),
    (25.4805, 0.6, (1.546, 56)),  # 5
    (280.361, 0.15, None),
    (6.8578, 0.5, (1.668, 20.4)),
    (4.1539, 1.0, None),
    (INF, 1.5, (1.519, 64.2)),
    (INF, 3.0, (1.519, 64.2)),  # 10
    (INF, 3.7, (1.519, 64.2)),
    (INF, 0.3, None),
    (INF, 4.0, (1.519, 64.2)),
    (INF, 3.7, (1.519, 64.2)),
    (INF, 1.85, (1.519, 64.2)),  # 15
    (INF, 0.3, None),
    (INF, 0.21, (1.519, 64.2)),
    (INF, 0.09, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.248, -1.36e-04, -9.94e-06, -6.83e-07, -4.67e-08, -3.49e-09, -2.51e-10, -1.55e-11, -4.29e-12, -2.57e-12),
    2: (-526.0, 7.07e-05, 3.29e-06, -6.52e-08, -5.17e-08, -9.82e-09, -1.48e-09, -1.86e-10, -9.4e-12, 6.09e-12),
    3: (-2870.0, -2.79e-05, -1.36e-07, 3.07e-07, 7.38e-08, 1.2e-08, 1.61e-09, 1.7e-10, 1.15e-12, -8.41e-12),
    4: (-388000.0, 3.67e-06, -1.01e-06, -2.13e-07, -2.61e-08, 9.62e-10, 1.16e-09, 2.66e-10, 2.23e-11, -8.69e-12),
    5: (1.05, 2.98e-05, 3.93e-06, 4.62e-07, 7.92e-08, 8.2e-09, -4.76e-10, -3.78e-10, -5.21e-11, 1.97e-11),
    6: (-201.0, -7.58e-05, -7.35e-06, -6.77e-07, -1.34e-07, -2.66e-08, -4.72e-09, -1.09e-09, -4.27e-10, -1.96e-10),
    7: (0.179, 4.94e-05, -3.32e-06, -2.03e-06, -4.73e-07, -1.12e-07, -3.03e-08, -8.66e-09, -2.49e-09, -7.1e-10),
    8: (-0.0364, -1.17e-04, -2.82e-07, 2.68e-06, 2.31e-07, -1.28e-07, -7.78e-08, -2.24e-08, -7.21e-09, -1.43e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12386154B2/table-9")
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
