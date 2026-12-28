"""US10746974B2/embodiment-4: telephoto lens, 16 elements, 490 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 490 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (201.829, 12.65, (1.43875, 94.66)),  # 1
    (-2584.782, 145.6, None),
    (99.23, 10.81, (1.43875, 94.66)),
    (-674.848, 0.62, None),
    (-421.257, 1.85, (1.83481, 42.73)),  # 5
    (153.735, 0.11, None),
    (80.555, 8.63, (1.43875, 94.66)),
    (368.255, 28.36, None),
    (74.699, 2.9, (2.00272, 19.32)),
    (98.791, 0.15, None),  # 10
    (78.098, 2.1, (1.83481, 42.74)),
    (38.833, 8.54, (1.437, 95.1)),
    (135.622, 12.05, None),
    (INF, 3.76, None),  # 14: stop
    (750.127, 1.6, (1.59522, 67.74)),  # 15
    (70.99, 30.8, None),
    (293.983, 1.3, (1.89286, 20.36)),
    (47.43, 4.93, (1.8061, 33.27)),
    (-203.081, 13.38, None),
    (96.113, 4.04, (1.6668, 33.05)),  # 20
    (-51.209, 1.3, (1.59522, 67.74)),
    (50.541, 2.76, None),
    (-130.758, 1.1, (1.7725, 49.6)),
    (65.161, 4.17, None),
    (75.415, 2.87, (1.76182, 26.52)),  # 25
    (-562.596, 32.03, None),
    (67.718, 4.61, (1.66565, 35.64)),
    (-1350.843, 1.5, (1.92286, 20.88)),
    (142.992, 5.0, None),
    (INF, 2.2, (1.51633, 64.14)),  # 30
    (INF, 59.42, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10746974B2/embodiment-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
