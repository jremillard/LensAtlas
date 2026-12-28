"""US10754169B2/embodiment-5: telephoto lens, 13 elements, 290.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 290.9 / 2.88
HALF_FIELD = 4.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (199.824, 8.43, (1.48749, 70.2)),  # 1
    (1198.093, 0.15, None),
    (85.877, 21.74, (1.43875, 94.9)),
    (-442.638, 10.04, None),
    (-365.863, 2.4, (1.67003, 47.2)),  # 5
    (259.063, 38.82, None),
    (68.899, 7.73, (2.001, 29.1)),
    (352.468, 0.76, None),
    (620.96, 2.4, (1.738, 32.3)),
    (42.14, 23.39, None),  # 10
    (59.08, 1.2, (1.57501, 41.5)),
    (28.43, 11.48, (1.58913, 61.1)),
    (195.411, 9.57, None),
    (INF, 1.5, None),  # 14: stop
    (474.739, 1.0, (1.83481, 42.7)),  # 15
    (54.044, 4.63, None),
    (-72.446, 5.38, (1.80809, 22.8)),
    (-27.587, 1.0, (1.738, 32.3)),
    (184.441, 2.32, None),
    (100.789, 8.01, (1.48749, 70.2)),  # 20
    (-36.562, 1.2, (1.80518, 25.5)),
    (-55.807, 33.25, None),
    (143.591, 9.67, (1.84666, 23.8)),
    (-1039.96, 77.08, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-5")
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
