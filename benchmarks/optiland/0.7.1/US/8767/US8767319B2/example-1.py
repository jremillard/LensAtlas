"""US8767319B2/example-1: camera lens, 10 elements, 85 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 85 / 1.45
HALF_FIELD = 14.333

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.231, 9.43, (1.62041, 60.3)),  # 1
    (281.169, 0.3, None),
    (39.221, 9.64, (1.804, 46.6)),
    (54.944, 3.708, None),
    (72.063, 2.09, (1.8061, 33.3)),  # 5
    (26.207, 17.306, None),
    (55.974, 2.31, (1.83481, 42.7)),
    (105.851, 2.814, None),
    (INF, 5.935, None),  # 9: stop
    (-40.001, 1.2, (1.69895, 30.1)),  # 10
    (67.072, 5.137, None),
    (-426.237, 3.07, (1.883, 40.8)),
    (-71.448, 0.15, None),
    (71.673, 6.873, (1.72916, 54.7)),
    (-58.34, 1.7, None),  # 15
    (-66.6, 3.7, (1.90366, 31.3)),
    (-37.963, 1.69, (1.64769, 33.8)),
    (51.067, 2.267, None),
    (85.957, 6.0, (1.834, 37.2)),
    (-85.957, 41.049867, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8767319B2/example-1")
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
