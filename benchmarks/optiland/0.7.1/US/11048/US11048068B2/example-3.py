"""US11048068B2/example-3: telephoto lens, 17 elements, 390 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 390 / 2.9
HALF_FIELD = 3.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (219.712, 14.09, (1.6968, 56.5)),  # 1
    (-22250.462, 90.03, None),
    (97.765, 17.06, (1.437, 95.1)),
    (-358.054, 3.17, (1.738, 32.3)),
    (78.272, 0.5, None),  # 5
    (72.132, 13.13, (1.43387, 95.1)),
    (447.067, 52.45, None),
    (INF, 1.25, None),  # 8: stop
    (68.523, 9.59, (2.00272, 19.3)),
    (-1500.656, 1.5, (2.00069, 25.5)),  # 10
    (53.294, 31.49, None),
    (65.142, 1.5, (2.00272, 19.3)),
    (53.418, 5.96, (1.65844, 50.9)),
    (472.766, 2.5, None),
    (201.708, 2.83, (2.00272, 19.3)),  # 15
    (-495.946, 1.35, (1.7725, 49.6)),
    (68.571, 2.97, None),
    (-122.374, 1.31, (1.53775, 74.7)),
    (177.165, 7.4, None),
    (-284.467, 7.64, (1.54072, 47.2)),  # 20
    (-24.365, 1.42, (1.67, 57.3)),
    (133.379, 7.27, None),
    (135.474, 12.39, (1.85026, 32.3)),
    (-30.486, 1.55, (2.00272, 19.3)),
    (-48.631, 27.91, None),  # 25
    (-40.218, 1.67, (2.00069, 25.5)),
    (-510.475, 0.8, None),
    (66.206, 8.64, (1.51633, 64.1)),
    (-107.458, 30.61, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11048068B2/example-3")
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
