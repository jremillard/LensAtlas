"""US12838413B2/table-10: camera lens, 7 elements, 5.7 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent
EPD = 5.7 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.64, 1.49, (1.77, 49.5)),  # 1
    (4.07, 5.56, None),
    (-17.66, 5.81, (1.81, 41)),
    (-14.07, 0.54, None),
    (20.52, 4.58, (1.52, 64.2)),  # 5
    (12.23, 2.23, None),
    (17.92, 4.47, (1.73, 54.7)),
    (-17.92, 0.2, None),
    (INF, 2.11, None),  # 9: stop
    (10.81, 4.2, (1.57, 71.3)),  # 10
    (-10.81, 0.6, (1.74, 27.8)),
    (8.22, 2.32, None),
    (12.37, 3.5, (1.59, 67)),
    (-12.05, 4.0, None),
    (INF, 0.3, (1.52, 64.2)),  # 15
    (INF, 1.77, None),
    (INF, 0.5, (1.52, 64.2)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.32, -5.64e-04, 3.37e-06, -1.02e-08),
    2: (-1.0, 9.12e-05, -5.45e-06, -1.8e-08),
    13: (-1.5, -1.99e-05, 1.61e-06, -6.28e-08),
    14: (-8.42, -3.04e-04, 6.2e-06, -1.5e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12838413B2/table-10")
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
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
