"""US7864451B2/example-3: telephoto lens, 15 elements, 103 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 103 / 2.92
HALF_FIELD = 11.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (114.942, 5.89, (1.72916, 54.7)),  # 1
    (-142.878, 0.15, None),
    (46.758, 5.21, (1.72916, 54.7)),
    (230.168, 2.57, None),
    (-148.763, 1.8, (1.801, 35)),  # 5
    (42.577, 0.73, None),
    (39.606, 6.31, (1.497, 81.5)),
    (-104.794, 1.31, None),
    (-2039.621, 1.4, (1.72047, 34.7)),
    (26.382, 4.87, None),  # 10
    (-58.839, 1.3, (1.53172, 48.8)),
    (31.229, 4.4, (1.84666, 23.9)),
    (-1411.125, 20.23, None),
    (-770.878, 2.2, (1.83481, 42.7)),
    (-150.612, 1.5, None),  # 15
    (INF, 2.14, None),
    (INF, 22.21, None),  # 17: stop
    (135.63, 4.0, (1.64, 60.1)),
    (-65.904, 0.5, None),
    (64.131, 5.72, (1.72916, 54.7)),  # 20
    (-59.208, 2.0, (1.84666, 23.9)),
    (166.52, 3.0, None),
    (-250.206, 2.9, (1.84666, 23.8)),
    (-71.103, 1.45, (1.71999, 50.2)),
    (39.068, 9.52, None),  # 25
    (-59.01, 2.4, (1.53172, 48.8)),
    (-109.061, 0.15, None),
    (88.965, 4.2, (1.7432, 49.3)),
    (-144.327, 44.41, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7864451B2/example-3")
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
