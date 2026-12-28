"""US10228534B2/example-13: telephoto lens, 17 elements, 488.82 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 488.82 / 4.1
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (163.339, 13.35, (1.5927, 35.3)),  # 1
    (943.811, 144.8, None),
    (104.653, 12.0, (1.43387, 95.1)),
    (-116.617, 0.15, None),
    (-117.086, 2.3, (1.85478, 24.8)),  # 5
    (80.844, 0.15, None),
    (77.117, 12.13, (1.43387, 95.1)),
    (-114.243, 0.15, None),
    (95.689, 3.57, (1.89286, 20.4)),
    (129.498, 4.81, None),  # 10
    (-174.822, 2.0, (1.48749, 70.2)),
    (146.631, 43.95, None),
    (107.088, 10.02, (1.64769, 33.8)),
    (-72.534, 2.2, (1.58913, 61.1)),
    (-4440.551, 2.95, None),  # 15
    (INF, 8.01, None),  # 16: stop
    (702.56, 1.9, (1.84666, 23.8)),
    (47.597, 7.46, (1.6134, 44.3)),
    (-126.474, 19.15, None),
    (122.013, 3.76, (1.84666, 23.8)),  # 20
    (-71.635, 1.4, (1.76385, 48.5)),
    (34.538, 6.95, None),
    (-64.82, 1.4, (1.76385, 48.5)),
    (90.115, 2.28, None),
    (139.671, 9.08, (1.738, 32.3)),  # 25
    (-21.978, 1.7, (1.76385, 48.5)),
    (-232.122, 0.96, None),
    (78.499, 8.15, (1.738, 32.3)),
    (-47.55, 1.9, (1.89286, 20.4)),
    (-127.714, 82.5, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-13")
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
