"""US11372206B2/example-3: camera lens, 14 elements, 96.96 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 96.96 / 2.92
HALF_FIELD = 12.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (181.508, 4.37, (1.755, 52.3)),  # 1
    (-93.628, 0.2, None),
    (46.19, 4.55, (1.618, 63.4)),
    (-3054.076, 1.15, None),
    (-108.797, 2.0, (1.84666, 23.8)),  # 5
    (98.57, 0.19, None),
    (41.581, 3.1, (1.59522, 67.7)),
    (109.862, 1.93, None),
    (181.348, 1.5, (2.001, 29.1)),
    (37.857, 2.58, None),  # 10
    (-389.867, 1.5, (1.8919, 37.1)),
    (27.6, 4.38, (1.95906, 17.5)),
    (159.635, 20.87, None),
    (INF, 1.07, None),  # 14: stop
    (179.704, 3.78, (1.804, 46.5)),  # 15
    (-57.235, 0.19, None),
    (53.636, 6.32, (1.755, 52.3)),
    (-31.881, 1.5, (1.89286, 20.4)),
    (-120.842, 1.64, None),
    (-97.161, 2.97, (1.92286, 18.9)),  # 20
    (-30.599, 0.99, (1.72047, 34.7)),
    (39.794, 29.87, None),
    (-24.877, 1.99, (1.755, 52.3)),
    (504.684, 0.19, None),
    (73.407, 9.13, (1.48749, 70.2)),  # 25
    (-38.742, 10.61, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372206B2/example-3")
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
