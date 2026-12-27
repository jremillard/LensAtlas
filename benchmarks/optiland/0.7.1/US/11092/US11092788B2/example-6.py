"""US11092788B2/example-6: camera lens, 11 elements, 16.125 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 16.125 / 1.83
HALF_FIELD = 30.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.73167, 1.0, (2.001, 29.13)),  # 1
    (14.49563, 3.746, None),
    (-444.18784, 1.0, (1.92286, 18.9)),
    (22.27688, 2.898, None),
    (-68.22033, 1.0, (1.84666, 23.78)),  # 5
    (41.16228, 4.784, (1.95906, 17.47)),
    (-63.84512, 0.2, None),
    (30.29153, 4.5, (1.90366, 31.34)),
    (-44.872, 12.577, None),
    (INF, 5.585, None),  # 10
    (-10.86889, 1.0, (1.7847, 26.29)),  # 11: stop
    (-2227.17791, 0.895, None),
    (-39.58728, 3.0, (1.72916, 54.68)),
    (-16.88509, 0.5, None),
    (293.7604, 4.17, (1.6516, 58.55)),  # 15
    (-18.63663, 0.2, None),
    (72.55738, 0.8, (1.90043, 37.37)),
    (21.44585, 4.909, (1.497, 81.54)),
    (-52.38429, 0.3, None),
    (27.6869, 3.0, (1.7859, 44.2)),  # 20
    (77.72216, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 11.568, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092788B2/example-6")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
