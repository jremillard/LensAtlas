"""US12638658B2/table-1: camera lens, 5 elements, 30.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 30.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.841, (1.723, 29.5)),  # 1: stop
    (INF, 2.841, (1.723, 29.5)),
    (INF, 2.524, None),
    (8.738, 1.548, (1.534, 55.7)),
    (-31.095, 0.213, None),  # 5
    (140.843, 0.8, (1.615, 26)),
    (11.25, 9.35, None),
    (7.261, 1.098, (1.671, 19.2)),
    (19.869, 0.3, None),
    (32.049, 1.181, (1.615, 26)),  # 10
    (4.391, 0.249, None),
    (7.266, 0.869, (1.546, 56.1)),
    (13.124, 1.0, None),
    (INF, 0.2, (1.55, 30)),
    (INF, 0.7, (1.333, 90)),  # 15
    (INF, 0.1, (1.55, 30)),
    (INF, 8.0, None),
    (INF, 0.11, (1.519, 64.2)),
    (INF, 2.762, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-1.737, 3.729e-05, -1.321e-07, -7.755e-08, -3.133e-11, -2.28e-12, -2.11e-13, -2.094e-14),
    5: (-4.266, 1.439e-04, -1.491e-06, -1.191e-07, -8.856e-11, -6.24e-12, -3.167e-13, 6.563e-15),
    6: (-86.696, -2.448e-04, 8.942e-06, 3.365e-08, 1.123e-11, 5.686e-13, -5.776e-14, -5.572e-14),
    7: (-0.627, -4.43e-04, 5.76e-06, -4.768e-08, 1.637e-10, -7.687e-13, -6.511e-13, -1.804e-13),
    8: (-0.588, -3.838e-04, 6.445e-06, -2.24e-07, 4.713e-09, 6.781e-10, -2.19e-11, -3.707e-14),
    9: (15.691, -5.397e-04, 3.382e-05, -4.984e-07, 1.08e-09, 1.17e-09, 1.315e-11, 4.003e-13),
    10: (84.47, -4.376e-04, -1.8e-05, -3.249e-06, 1.132e-09, 2.708e-10, 1.969e-12, 2.899e-13),
    11: (-0.802, -7.341e-04, 3.249e-06, -1.648e-05, 1.142e-09, 1.417e-10, -1.886e-12, -6.327e-12),
    12: (-2.134, -1.4e-03, 2.984e-06, -5.628e-06, -3.223e-10, 3.002e-11, 7.095e-12, 1.507e-12),
    13: (-34.05, -3.155e-04, -8.303e-05, -3.425e-05, -2.509e-09, -2.136e-10, 8.87e-12, 5.04e-12),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12638658B2/table-1")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
