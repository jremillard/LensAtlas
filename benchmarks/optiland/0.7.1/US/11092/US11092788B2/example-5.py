"""US11092788B2/example-5: camera lens, 10 elements, 16.569 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.569 / 1.83
HALF_FIELD = 29.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.49875, 1.0, (2.001, 29.13)),  # 1
    (15.15187, 4.1, None),
    (-54.61965, 1.0, (1.92286, 18.9)),
    (61.19695, 2.088, None),
    (-103.8684, 5.438, (1.95906, 17.47)),  # 5
    (-42.00037, 0.2, None),
    (30.28736, 4.5, (1.90366, 31.31)),
    (-54.59497, 11.758, None),
    (INF, 5.437, None),  # 9: stop
    (-11.51107, 1.0, (1.80518, 25.42)),  # 10
    (-133.17872, 1.086, None),
    (-22.18152, 3.0, (1.883, 40.76)),
    (-17.08487, 0.5, None),
    (-547.28017, 3.984, (1.62041, 60.29)),
    (-18.03807, 0.2, None),  # 15
    (50.39011, 0.8, (1.9165, 31.6)),
    (20.21356, 4.638, (1.497, 81.54)),
    (-93.26305, 0.3, None),
    (30.46261, 3.0, (1.7725, 49.6)),
    (427.32099, 10.0, None),  # 20
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 11.567, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092788B2/example-5")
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
