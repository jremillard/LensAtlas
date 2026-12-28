"""US12782696B2/example-1: camera lens, 6 elements, 18.441 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent
EPD = 18.441 / 1.98
HALF_FIELD = 13.604

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.8115, 1.163, (1.7625, 51.9)),  # 1
    (34.7231, 0.1, None),
    (9.3481, 1.41, (1.497, 81.61)),
    (22.7879, 0.17, None),
    (6.771, 1.688, (1.497, 81.61)),  # 5
    (18.0838, 0.657, None),
    (34.5707, 0.49, (1.90366, 31.31)),
    (4.548, 1.666, None),
    (INF, 4.115, None),  # 9: stop
    (14.2002, 2.24, (1.75666, 43.3)),  # 10
    (-9.6258, 2.195, None),
    (-7.7717, 0.52, (1.8061, 33.27)),
    (-63.4644, 2.641, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 1.006, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782696B2/example-1")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
