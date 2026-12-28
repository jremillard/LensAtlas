"""US9158096B2/table-9: telephoto lens, 10 elements, 44.72 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 44.72 / 1.8
HALF_FIELD = 6.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.904, 1.0, (1.8042, 46.5)),  # 1
    (21.194, 0.268, None),
    (21.595, 5.244, (1.48749, 70.4)),
    (146.538, 0.2, None),
    (27.584, 3.464, (1.497, 81.6)),  # 5
    (72.574, 0.2, None),
    (15.101, 5.6, (1.497, 81.6)),
    (43.146, 0.66, None),
    (17.391, 1.0, (1.7859, 44.2)),
    (9.425, 4.164, None),  # 10
    (11.284, 4.745, (1.6516, 58.5)),
    (127.77, 2.0, None),
    (895.554, 2.8, (1.83481, 42.7)),
    (-11.414, 0.8, (1.744, 44.8)),
    (7.719, 3.606, None),  # 15
    (INF, 1.516, None),  # 16: stop
    (-491.963, 0.8, (1.804, 46.6)),
    (12.328, 2.216, (1.697, 48.5)),
    (-17.514, 7.5, None),
    (INF, 1.05, (1.51633, 64.1)),  # 20
    (INF, 2.606184, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9158096B2/table-9")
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
