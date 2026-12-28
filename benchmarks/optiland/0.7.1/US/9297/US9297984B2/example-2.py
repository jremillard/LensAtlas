"""US9297984B2/example-2: telephoto lens, 16 elements, 293.991 mm, f/3.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 293.991 / 3.79
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (129.053, 6.5, (1.48749, 70.23)),  # 1
    (524.363, 9.0, None),
    (54.665, 11.5, (1.497, 81.54)),
    (227.526, 2.0, (1.83481, 42.71)),
    (127.067, 22.0, None),  # 5
    (65.938, 2.0, (1.801, 34.97)),
    (30.235, 11.51, (1.497, 81.54)),
    (333.862, 13.109, None),
    (101.957, 6.63, (1.84666, 23.78)),
    (-55.37, 2.0, (1.801, 34.97)),  # 10
    (150.959, 1.85, None),
    (-226.65, 1.5, (1.8, 29.84)),
    (137.511, 18.804, None),
    (INF, 6.0, None),  # 14: stop
    (-172.777, 2.409, (1.84666, 23.78)),  # 15
    (-40.436, 0.1, None),
    (-42.309, 0.9, (1.7725, 49.6)),
    (40.347, 35.785, None),
    (68.843, 3.787, (1.883, 40.76)),
    (-129.27, 0.954, None),  # 20
    (-70.637, 1.0, (1.92286, 18.9)),
    (-1887.125, 0.1, None),
    (65.708, 4.0, (1.60311, 60.64)),
    (-108.573, 2.5, None),
    (123.098, 3.866, (1.71736, 29.52)),  # 25
    (-41.995, 0.1, None),
    (-41.898, 1.0, (1.883, 40.76)),
    (43.554, 16.332, None),
    (-94.313, 2.61, (1.60342, 38.03)),
    (-44.999, 38.72103, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9297984B2/example-2")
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
