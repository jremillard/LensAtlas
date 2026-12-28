"""US12504607B2/table-1: miniature camera lens, 8 elements, 9.96 mm, f/1.8242. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.96 / 1.8242
HALF_FIELD = 38.5123

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.7276, 0.4951, (1.546, 56)),  # 1: stop
    (3.9638, 0.1873, None),
    (3.7251, 1.231, (1.546, 56)),
    (21.5319, 0.171, None),
    (15.5401, 0.28, (1.667, 20.4)),  # 5
    (6.5463, 0.3193, None),
    (13.3616, 0.5352, (1.546, 56)),
    (31.9754, 0.7601, None),
    (-16.3802, 0.7091, (1.677, 19.2)),
    (-111.214, 0.5833, None),  # 10
    (-33.1684, 0.6897, (1.644, 23.5)),
    (-24.714, 0.6957, None),
    (5.2876, 1.0095, (1.57, 37.4)),
    (21.5263, 0.6062, None),
    (5.1319, 0.4187, (1.537, 55.7)),  # 15
    (2.3122, 1.8836, None),
    (INF, 0.23, (1.518, 64.2)),
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.26, 4.67e-03, -8.16e-04, 5.57e-04, -5.05e-04, 3.32e-04, -1.62e-04, 5.76e-05, -1.49e-05, 2.8e-06),
    2: (-8.1, 5.36e-03, -3.32e-03, 1.97e-03, -1.25e-03, 7.11e-04, -3.26e-04, 1.15e-04, -3.05e-05, 5.99e-06),
    3: (-3.89, 1.28e-03, -1.03e-03, 1.62e-03, -1.82e-03, 1.54e-03, -9.28e-04, 4e-04, -1.24e-04, 2.77e-05),
    4: (-55.6, -5.97e-03, 9e-04, -3.44e-04, 7.93e-04, -8.82e-04, 5.9e-04, -2.65e-04, 8.38e-05, -1.88e-05),
    5: (17.0, -6.01e-03, 2.2e-03, -2.11e-04, 1.52e-04, -9.51e-05, -9.96e-05, 1.6e-04, -9.93e-05, 3.63e-05),
    6: (6.02, -3.66e-03, 5.55e-04, 7.88e-04, -1.42e-03, 1.54e-03, -1.26e-03, 7.5e-04, -3.14e-04, 9.16e-05),
    7: (-19.3, -1.81e-03, 8.99e-04, -4.16e-03, 7.88e-03, -9.49e-03, 7.93e-03, -4.72e-03, 2.03e-03, -6.34e-04),
    8: (61.0, -3.64e-03, 2.07e-05, -8.25e-05, -2.6e-04, 7.01e-04, -6.76e-04, 3.67e-04, -1.16e-04, 1.74e-05),
    9: (-24.6, -1.37e-02, 1.87e-04, -2.83e-04, -7.98e-04, 1.86e-03, -2.07e-03, 1.48e-03, -7.24e-04, 2.48e-04),
    10: (-96.0, -1.13e-02, -1.53e-03, 4.14e-03, -5.67e-03, 4.93e-03, -3e-03, 1.33e-03, -4.3e-04, 1.02e-04),
    11: (15.4, -1.33e-02, 5.75e-04, 2.03e-03, -1.75e-03, 7.91e-04, -2.52e-04, 6.19e-05, -1.24e-05, 2.16e-06),
    12: (-80.4, -2.21e-02, 8.76e-04, 2.18e-03, -1.2e-03, 3.44e-04, -5.68e-05, 2.85e-06, 9.81e-07, -2.6e-07),
    13: (-11.2, 5.26e-03, -7.82e-03, 2.59e-03, -5.9e-04, 1.01e-04, -1.34e-05, 1.36e-06, -9.9e-08, 4.76e-09),
    14: (-89.7, 2.21e-02, -9.36e-03, 1.54e-03, 1.16e-05, -6.68e-05, 1.7e-05, -2.48e-06, 2.41e-07, -1.64e-08),
    15: (-40.3, -3.83e-02, 9.04e-03, -2.11e-03, 4.34e-04, -6.49e-05, 6.77e-06, -4.97e-07, 2.61e-08, -9.83e-10),
    16: (-7.81, -3.04e-02, 7.05e-03, -1.42e-03, 2.37e-04, -3.04e-05, 2.91e-06, -2.05e-07, 1.05e-08, -3.88e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12504607B2/table-1")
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
# From surface 16, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[15:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
