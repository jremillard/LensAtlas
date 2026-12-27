"""US7924510B2/example-10: camera lens, 6 elements, 5.72 mm, f/2. Optiland 0.7.1.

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
    (-74.1533, 0.63201, (1.7725, 49.6)),  # 1
    (5.7227, 4.11305, None),
    (75.6884, 1.93859, (1.801, 35)),
    (-21.081, 0.17031, None),
    (6.6432, 3.6348, (1.755, 52.3)),  # 5
    (-33.5285, 1.06284, None),
    (INF, 0.74112, None),  # 7: stop
    (-7.7989, 0.6102, (2.0017, 20.6)),
    (7.7989, 0.57785, None),
    (31.2759, 1.40512, (1.83481, 42.7)),  # 10
    (-6.8593, 0.1, None),
    (7.8183, 2.95932, (1.755, 52.3)),
    (53.1785, 5.617172, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-10")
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
