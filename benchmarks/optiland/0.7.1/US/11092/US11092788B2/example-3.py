"""US11092788B2/example-3: camera lens, 10 elements, 16.43 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 16.43 / 1.84
HALF_FIELD = 30.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.1623, 1.81, (1.85151, 40.73)),  # 1
    (15.45359, 4.3, None),
    (INF, 1.0, (1.48749, 70.42)),
    (19.96225, 3.31, None),
    (INF, 5.77, (1.90366, 31.42)),  # 5
    (-41.01353, 3.3, None),
    (29.60975, 9.58, (1.713, 53.87)),
    (-29.60975, 0.24, None),
    (INF, 1.0, (1.62589, 35.71)),
    (33.39281, 7.69, None),  # 10
    (INF, 5.2, None),  # 11: stop
    (-12.32758, 1.0, (1.69895, 30.05)),
    (INF, 0.56, None),
    (-43.45462, 4.57, (1.80401, 46.57)),
    (-17.7358, 0.58, None),  # 15
    (164.25602, 1.24, (1.84667, 23.79)),
    (29.279, 4.5, (1.618, 63.4)),
    (-29.279, 1.04, None),
    (46.98786, 4.46, (1.80401, 46.57)),
    (-75.82447, 10.0, None),  # 20
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 11.205, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092788B2/example-3")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
