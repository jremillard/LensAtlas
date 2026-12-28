"""US10754169B2/embodiment-1: telephoto lens, 12 elements, 133.33 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 133.33 / 2.06
HALF_FIELD = 9.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.363, 7.8, (1.48749, 70.2)),  # 1
    (449.97, 0.15, None),
    (52.309, 11.1, (1.497, 81.5)),
    (469.993, 0.15, None),
    (54.389, 4.78, (1.91082, 35.3)),  # 5
    (84.133, 5.53, None),
    (257.056, 2.4, (1.738, 32.3)),
    (30.548, 28.16, None),
    (84.995, 1.2, (1.673, 38.1)),
    (25.353, 6.98, (1.76385, 48.5)),  # 10
    (263.626, 2.5, None),
    (INF, 1.5, None),  # 12: stop
    (158.284, 1.0, (1.6935, 53.2)),
    (39.128, 4.29, None),
    (-58.093, 4.89, (1.80809, 22.8)),  # 15
    (-22.336, 1.0, (1.72047, 34.7)),
    (274.565, 8.42, None),
    (144.993, 7.23, (1.58913, 61.1)),
    (-35.084, 1.2, (1.80518, 25.4)),
    (-57.695, 0.54, None),  # 20
    (99.907, 4.21, (1.804, 46.6)),
    (-1041.667, 54.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-1")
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
