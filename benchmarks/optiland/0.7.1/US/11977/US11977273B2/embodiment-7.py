"""US11977273B2/embodiment-7: miniature camera lens, 3 elements, 1.35 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.35 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.054, None),  # 1: stop
    (0.812, 0.24, (1.544, 56)),
    (7.354, 0.255, None),
    (-0.734, 0.34, (1.544, 56)),
    (-0.394, 0.021, None),  # 5
    (1.025, 0.21, (1.642, 22.5)),
    (0.432, 0.201, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.05, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1393, -7.3926e-01, 1.8625e+01, -2.2619e+02, 7.4916e+02, 5.3269e+03, -3.2677e+04, 1.5279e+04),
    3: (-0.6103, 3.7318e-01, -1.2873e+01, 2.0059e+02, -1.5104e+03, 7.4356e+03, -3.5126e+03, -8.2314e+04),
    4: (0.22647, 1.3237e+00, -3.6706e+01, 3.4957e+02, -1.8986e+03, 1.0237e+04, -2.7348e+04, 1.1181e+04),
    5: (-3.2676, -2.6809e+00, 3.9478e+00, -1.8309e+00, -7.1354e+00, 3.946e+02, -6.175e+02, 2.3095e+02),
    6: (-3.8347, -3.4322e+00, 7.1935e+00, -5.4098e+00, 1.1498e+01, -7.0522e+01, -1.9064e+01, -5.6151e+01),
    7: (-5.3534, -1.8281e+00, 4.4218e+00, -5.1237e+00, -2.932e+00, 1.1543e+01, -9.4739e+00, 2.0518e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11977273B2/embodiment-7")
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
