"""US11042012B2/table-1: telephoto lens, 18 elements, 392 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392 / 2.9
HALF_FIELD = 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (208.863, 12.81, (1.59522, 67.7)),  # 1
    (2382.509, 111.8, None),
    (102.362, 15.74, (1.437, 95.1)),
    (-468.113, 0.0, None),
    (-468.113, 1.5, (1.8061, 33.3)),  # 5
    (114.87, 2.04, None),
    (100.771, 11.33, (1.437, 95.1)),
    (INF, 16.95, None),
    (82.389, 5.78, (1.89286, 20.4)),
    (140.543, 0.2, None),  # 10
    (73.987, 2.0, (1.834, 37.2)),
    (42.707, 11.7, (1.437, 95.1)),
    (117.076, 7.33, None),
    (INF, 5.0, None),  # 14: stop
    (2203.612, 1.6, (1.618, 63.4)),  # 15
    (70.804, 55.04, None),
    (90.626, 1.4, (1.89286, 20.4)),
    (63.622, 6.17, (1.51742, 52.4)),
    (-141.334, 1.0, None),
    (62.995, 6.11, (1.8061, 33.3)),  # 20
    (-112.871, 1.2, (1.53775, 74.7)),
    (28.36, 7.05, None),
    (-61.753, 1.2, (1.72916, 54.7)),
    (49.029, 1.23, None),
    (58.72, 3.29, (1.65412, 39.7)),  # 25
    (384.248, 6.25, None),
    (51.293, 12.56, (1.64769, 33.8)),
    (-41.167, 1.7, (1.8081, 22.8)),
    (-94.283, 8.0, None),
    (-67.868, 2.0, (1.85025, 30.1)),  # 30
    (65.755, 1.0, None),
    (54.455, 8.04, (1.56732, 42.8)),
    (-98.899, 31.01, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11042012B2/table-1")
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
