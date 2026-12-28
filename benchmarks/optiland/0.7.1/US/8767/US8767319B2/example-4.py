"""US8767319B2/example-4: camera lens, 10 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 85 / 1.43
HALF_FIELD = 14.418

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.198, 10.315, (1.834, 37.4)),  # 1
    (327.344, 0.15, None),
    (41.681, 8.179, (1.90366, 31.3)),
    (68.701, 2.081, None),
    (113.319, 3.181, (1.84666, 23.8)),  # 5
    (28.999, 8.083, None),
    (113.963, 2.0, (1.84666, 23.8)),
    (48.226, 12.462, None),
    (59.704, 4.038, (1.8042, 46.5)),
    (-581.028, 3.379, None),  # 10
    (-53.503, 1.25, (1.7552, 27.5)),
    (108.784, 2.972, None),
    (INF, 5.557, None),  # 13: stop
    (-119.44, 2.052, (1.8042, 46.5)),
    (-64.727, 0.65, None),  # 15
    (76.704, 7.612, (1.83481, 42.7)),
    (-105.687, 2.52, None),
    (-80.068, 2.164, (1.58144, 40.9)),
    (54.853, 3.385, None),
    (120.062, 8.399, (1.83481, 42.7)),  # 20
    (-72.076, 39.349115, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8767319B2/example-4")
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
