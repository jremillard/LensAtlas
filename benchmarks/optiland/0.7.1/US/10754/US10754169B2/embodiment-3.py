"""US10754169B2/embodiment-3: camera lens, 12 elements, 84 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84 / 1.86
HALF_FIELD = 14.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.298, 4.52, (1.8515, 40.8)),  # 1
    (114.641, 0.15, None),
    (48.128, 8.4, (1.59522, 67.7)),
    (563.894, 0.15, None),
    (44.062, 2.99, (1.83481, 42.7)),  # 5
    (51.161, 3.3, None),
    (671.489, 1.8, (1.6398, 34.5)),
    (27.804, 15.15, None),
    (66.262, 1.2, (1.72825, 28.5)),
    (23.192, 6.44, (1.8515, 40.8)),  # 10
    (266.131, 2.5, None),
    (INF, 1.5, None),  # 12: stop
    (97.709, 1.0, (1.51742, 52.4)),
    (31.177, 4.35, None),
    (-44.176, 4.6, (1.80809, 22.8)),  # 15
    (-21.698, 1.0, (1.62004, 36.3)),
    (81.987, 2.73, None),
    (70.211, 8.51, (1.72916, 54.7)),
    (-25.271, 1.2, (1.90366, 31.3)),
    (-65.965, 4.44, None),  # 20
    (87.994, 4.2, (1.8515, 40.8)),
    (-1041.667, 37.99, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-3")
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
