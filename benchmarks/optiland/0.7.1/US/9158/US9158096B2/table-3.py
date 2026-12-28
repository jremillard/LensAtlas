"""US9158096B2/table-3: telephoto lens, 10 elements, 44.73 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 44.73 / 1.8
HALF_FIELD = 6.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.211, 2.973, (1.48749, 70.4)),  # 1
    (-1236.44, 0.2, None),
    (32.913, 3.778, (1.497, 81.6)),
    (136.656, 0.1, None),
    (17.053, 5.349, (1.497, 81.6)),  # 5
    (88.754, 2.202, None),
    (90.994, 1.0, (1.62588, 35.7)),
    (11.932, 5.472, None),
    (13.158, 0.8, (1.83481, 42.7)),
    (8.233, 4.123, (1.7433, 49.2)),  # 10
    (57.037, 2.0, None),
    (351.022, 2.428, (1.834, 37.3)),
    (-10.127, 1.0, (1.83481, 42.7)),
    (9.386, 3.298, None),
    (INF, 1.563, None),  # 15: stop
    (-131.531, 0.8, (1.8061, 33.3)),
    (15.708, 2.0, (1.883, 40.8)),
    (-17.006, 8.0, None),
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 2.966266, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9158096B2/table-3")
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
