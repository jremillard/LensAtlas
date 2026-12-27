"""US7924510B2/example-3: camera lens, 6 elements, 5.75 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.75 / 1.5
HALF_FIELD = 27.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-17.1056, 0.67781, (1.84016, 42.7)),  # 1
    (7.1362, 2.60612, None),
    (16.1261, 3.60477, (1.83285, 44.6)),
    (-10.4906, 0.10641, None),
    (7.0738, 2.01853, (1.72679, 55.1)),  # 5
    (17.156, 2.05918, None),
    (INF, 0.43205, None),  # 7: stop
    (-8.9674, 0.6, (1.92286, 18.9)),
    (8.9674, 0.44244, None),
    (-361.47, 2.50568, (1.84851, 43.1)),  # 10
    (-7.5521, 0.1, None),
    (8.8441, 2.55015, (1.74074, 5.39)),
    (-36.6385, 5.236412, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-3")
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
