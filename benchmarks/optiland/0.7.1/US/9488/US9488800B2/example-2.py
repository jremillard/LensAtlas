"""US9488800B2/example-2: wide-angle lens, 14 elements, 24.28 mm, f/4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 24.28 / 4.95
HALF_FIELD = 52.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.0, 5.73, (1.7725, 49.6)),  # 1
    (86.528, 0.16, None),
    (29.837, 1.68, (1.95906, 17.5)),
    (15.927, 6.57, None),
    (38.462, 1.3, (1.883, 40.8)),  # 5
    (16.395, 3.78, None),
    (50.218, 1.2, (1.883, 40.8)),
    (25.4, 1.98, None),
    (100.0, 16.95, (1.54072, 47.2)),
    (-25.612, 0.16, None),  # 10
    (-44.023, 8.0, (1.6968, 55.5)),
    (20.0, 0.18, None),
    (22.765, 5.89, (1.902, 25.1)),
    (-11.294, 1.01, (1.84666, 23.9)),
    (-68.841, 2.71, None),  # 15
    (INF, 12.04, None),  # 16: stop
    (-313.036, 1.0, (1.804, 46.6)),
    (65.308, 0.16, None),
    (25.177, 4.67, (1.58144, 40.7)),
    (-50.559, 0.2, None),  # 20
    (187.831, 1.13, (2.00069, 25.5)),
    (17.501, 13.04, (1.497, 81.6)),
    (-14.923, 1.25, (1.883, 40.8)),
    (-32.871, 0.16, None),
    (-80.603, 5.88, (1.618, 63.4)),  # 25
    (-25.374, 57.0, None),
    (INF, 1.74, (1.5168, 64.2)),
    (INF, 2.857976, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9488800B2/example-2")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
