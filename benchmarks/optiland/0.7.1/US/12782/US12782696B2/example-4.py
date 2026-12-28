"""US12782696B2/example-4: camera lens, 7 elements, 15.361 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 15.361 / 1.65
HALF_FIELD = 17.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.0621, 1.533, (1.8042, 46.5)),  # 1
    (-1655.6058, 0.22, None),
    (11.1051, 1.897, (1.7725, 49.62)),
    (33.3982, 2.069, None),
    (-88.8186, 0.6, (1.69895, 30.05)),  # 5
    (8.6361, 1.108, None),
    (INF, 5.017, None),  # 7: stop
    (11.5135, 3.987, (1.618, 63.39)),
    (-32.7094, 0.22, None),
    (23.7072, 5.0, (1.881, 40.14)),  # 10
    (-10.3589, 1.794, (1.75211, 25.05)),
    (-840.8044, 1.583, None),
    (-7.4582, 0.6, (1.5927, 35.45)),
    (-152.2476, 0.3, None),
    (INF, 0.5, (1.5168, 64.2)),  # 15
    (INF, 1.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.607, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782696B2/example-4")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
