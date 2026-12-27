"""US8498065B2/example-4: camera lens, 8 elements, 51.63 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.63 / 1.25
HALF_FIELD = 23.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.574, 5.5, (1.90366, 31.31)),  # 1
    (206.0906, 0.2, None),
    (29.5832, 6.0, (2.0033, 28.27)),
    (38.8499, 2.0, None),
    (41.1771, 2.0, (1.92286, 18.9)),  # 5
    (19.7787, 9.5, None),
    (INF, 9.2, None),  # 7: stop
    (-19.4166, 2.0, (1.805181, 25.42)),
    (3374.4434, 7.0, (1.804, 46.57)),
    (-36.6779, 0.2, None),  # 10
    (-56.5118, 4.0, (1.882997, 40.76)),
    (-42.4595, 0.1, None),
    (-143.9382, 5.0, (1.834807, 42.71)),
    (-44.3487, 0.3, None),
    (103.1998, 4.0, (1.754999, 52.32)),  # 15
    (-161.9377, 37.937593, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498065B2/example-4")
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
