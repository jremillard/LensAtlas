"""US8427763B2/table-13: camera lens, 9 elements, 32 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 32 / 1.24
HALF_FIELD = 14.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.657, 5.5, (1.59319, 67.87)),  # 1
    (329.892, 0.3, None),
    (22.5026, 4.3, (1.59319, 67.87)),
    (63.9805, 0.2, None),
    (21.4046, 5.1, (1.816, 46.63)),  # 5
    (21.5939, 1.3, None),
    (57.8235, 1.3, (1.6727, 32.11)),
    (10.5445, 4.9, None),
    (INF, 4.0, None),  # 9: stop
    (-11.274, 1.3, (1.69895, 30.13)),  # 10
    (56.3778, 4.35, (1.883, 40.77)),
    (-19.0149, 0.15, None),
    (585.3078, 2.85, (1.755, 52.29)),
    (-33.361, 1.2, None),
    (40.4389, 4.3, (1.883, 40.77)),  # 15
    (-29.4995, 1.4, (1.76182, 26.56)),
    (880.5274, 5.1894, None),
    (INF, 0.5, (1.5168, 64.12)),
    (INF, 4.6, None),
    (INF, 1.87, (1.5168, 64.12)),  # 20
    (INF, 0.3, None),
    (INF, 0.7, (1.5168, 64.12)),
    (INF, 0.515986, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427763B2/table-13")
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
