"""US11307382B2/example-2: camera lens, 7 elements, 82.5 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 82.5 / 1.86
HALF_FIELD = 14.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.698, 6.48, (1.6968, 55.5)),  # 1
    (13605.519, 6.2, None),
    (36.11, 5.12, (1.59282, 68.6)),
    (91.341, 1.95, None),
    (-905.701, 1.2, (1.6727, 32.1)),  # 5
    (31.425, 13.27, None),
    (INF, 10.05, None),  # 7: stop
    (116.751, 2.92, (1.72916, 54.7)),
    (-117.67, 2.54, None),
    (-62.813, 1.0, (1.8, 29.8)),  # 10
    (60.998, 3.97, None),
    (66.454, 9.06, (1.95375, 32.3)),
    (-61.225, 19.52, None),
    (-33.369, 1.6, (1.78472, 25.7)),
    (-73.589, 16.344993, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307382B2/example-2")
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
