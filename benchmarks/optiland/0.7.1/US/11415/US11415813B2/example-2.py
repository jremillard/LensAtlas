"""US11415813B2/example-2: camera lens, 16 elements, 80.01 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 80.01 / 2.9
HALF_FIELD = 15.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (1141.331, 3.12, (2.00069, 25.5)),  # 1
    (-170.373, 0.3, None),
    (62.816, 3.89, (1.56907, 71.3)),
    (682.652, 2.19, None),
    (-144.504, 1.49, (1.75211, 25.1)),  # 5
    (40.711, 2.85, None),
    (70.627, 1.49, (1.963, 24.1)),
    (46.406, 5.02, (1.618, 63.4)),
    (-88.877, 1.47, None),
    (35.072, 3.39, (1.72916, 54.7)),  # 10
    (201.856, 2.56, None),
    (-280.066, 1.18, (1.883, 40.8)),
    (45.199, 1.79, None),
    (-583.132, 1.0, (1.863, 41.5)),
    (24.759, 3.51, (1.92286, 18.9)),  # 15
    (94.998, 19.56, None),
    (INF, 1.49, None),  # 17: stop
    (129.932, 3.72, (1.7725, 49.6)),
    (-51.02, 0.2, None),
    (57.349, 5.89, (1.64, 60.1)),  # 20
    (-23.551, 1.2, (1.80518, 25.4)),
    (-58.093, 1.56, None),
    (-48.448, 3.5, (2.0033, 28.3)),
    (-23.612, 1.1, (1.6779, 50.7)),
    (65.89, 27.26, None),  # 25
    (-21.027, 1.5, (1.963, 24.1)),
    (23285.436, 0.65, None),
    (167.356, 7.07, (1.83481, 42.7)),
    (-34.489, 13.72, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11415813B2/example-2")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
