"""US7924510B2/example-9: camera lens, 6 elements, 5.72 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.72 / 2
HALF_FIELD = 27.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-15.8322, 0.68, (1.835, 42.7)),  # 1
    (7.3822, 3.25, None),
    (125.1573, 2.09, (1.835, 42.7)),
    (-10.5395, 0.17, None),
    (6.5127, 3.51, (1.773, 49.6)),  # 5
    (-41.8796, 1.03, None),
    (INF, 0.72, None),  # 7: stop
    (-8.0951, 0.6, (2.144, 17.8)),
    (8.0951, 0.57, None),
    (-78.036, 2.5, (1.834, 37.2)),  # 10
    (-6.7242, 0.1, None),
    (9.1594, 2.44, (1.755, 52.3)),
    (-33.119, 5.177122, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-9")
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
