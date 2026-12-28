"""US11307382B2/example-4: camera lens, 13 elements, 98.5 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 98.5 / 2.05
HALF_FIELD = 12.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.142, 3.99, (1.59349, 67)),  # 1
    (247.758, 0.15, None),
    (38.802, 7.8, (1.497, 81.5)),
    (154.819, 0.15, None),
    (35.816, 4.97, (1.497, 81.5)),  # 5
    (64.596, 8.78, None),
    (149.262, 1.2, (1.73887, 28.1)),
    (24.692, 12.33, None),
    (INF, 4.0, None),  # 9: stop
    (56.184, 2.27, (1.95772, 31.6)),  # 10
    (205.265, 2.5, None),
    (-182.428, 3.16, (1.92286, 20.9)),
    (-31.805, 1.0, (1.77541, 35.8)),
    (35.974, 2.59, None),
    (38.749, 5.8, (1.8063, 46.3)),  # 15
    (-54.922, 1.6, (1.84697, 23.8)),
    (-113.085, 0.15, None),
    (2339.654, 2.0, (1.61636, 43.1)),
    (22.222, 6.01, (1.51608, 53.6)),
    (89.421, 4.59, None),  # 20
    (-32.428, 1.6, (1.92297, 20.9)),
    (-47.782, 0.15, None),
    (171.14, 2.42, (2.00103, 29.1)),
    (-486.41, 24.986951, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307382B2/example-4")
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
