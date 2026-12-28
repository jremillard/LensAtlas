"""US12055792B2/table-5: miniature camera lens, 7 elements, 6.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.3 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 41.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.25, 1.047, (1.544, 56.1)),  # 1: stop
    (9.03, 0.108, None),
    (16.17, 0.238, (1.68, 18.4)),
    (5.83, 0.568, None),
    (-14.23, 0.296, (1.646, 23.5)),  # 5
    (-5.55, 0.025, None),
    (-38.28, 0.23, (1.68, 19.2)),
    (15.5, 0.713, None),
    (-3.36, 0.3, (1.615, 26)),
    (-4.29, 0.163, None),  # 10
    (3.33, 0.768, (1.544, 56.1)),
    (11.73, 1.403, None),
    (-6.49, 0.39, (1.544, 55.7)),
    (5.52, 0.09, None),
    (INF, 0.11, (1.514, 64.2)),  # 15
    (INF, 0.65, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.2915, 1.9e-03, 6.6e-03, -1.2e-02, 1.4e-02, -9.9e-03, 4.3e-03, -1.1e-03, 1e-04, -8e-06),
    2: (-34.068, -3.5e-03, -5.9e-03, 9.5e-03, -2.5e-03, -3.5e-03, 3.3e-03, -1.2e-03, 2e-04, -2e-05),
    3: (81.964, 2.3e-03, -1.35e-02, 4.18e-02, -3.96e-02, 1.66e-02, 1.4e-03, -4.7e-03, 2e-03, -3e-04),
    4: (13.788, 8.8e-03, 1.56e-02, -7.75e-02, 2.341e-01, -3.769e-01, 3.549e-01, -1.969e-01, 5.98e-02, -7.6e-03),
    5: (79.525, -4.8e-03, 3.24e-02, -1.768e-01, 3.842e-01, -5.024e-01, 3.989e-01, -1.882e-01, 4.79e-02, -5e-03),
    6: (-20.722, 1.375e-01, -4.375e-01, 6.676e-01, -6.361e-01, 3.642e-01, -1.127e-01, 1.14e-02, 2.5e-03, -6e-04),
    7: (78.508, 1.231e-01, -4.838e-01, 7.515e-01, -7.423e-01, 4.785e-01, -1.955e-01, 4.84e-02, -6.6e-03, 4e-04),
    8: (-96.165, -1.23e-02, -7.15e-02, 8.14e-02, -5.71e-02, 2.74e-02, -8.6e-03, 1.8e-03, -2e-04, 2e-05),
    9: (-3.2358, 5.65e-02, -5.01e-02, 3.2e-02, -1.54e-02, 5e-03, -1.1e-03, 2e-04, -1e-05, 5e-07),
    10: (-0.5784, 1.19e-02, -1.85e-02, 1.49e-02, -5.4e-03, 9e-04, -2e-05, -1e-05, 2e-06, -9e-08),
    11: (-10.652, -2.9e-03, -7.3e-03, 3.2e-03, -7e-04, 8e-05, -6e-06, 3e-07, -7e-09, 8e-11),
    12: (-10.97, 1.99e-02, -1.42e-02, 4e-03, -6e-04, 7e-05, -4e-06, 2e-07, -4e-09, 4e-11),
    13: (-0.2065, -3.13e-02, 8.2e-03, -1.8e-03, 4e-04, -4e-05, 3e-06, -1e-07, 3e-09, -3e-11),
    14: (-29.868, -2.13e-02, 3.8e-03, -8e-04, 1e-04, -1e-05, 1e-06, -4e-08, 9e-10, -8e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12055792B2/table-5")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
