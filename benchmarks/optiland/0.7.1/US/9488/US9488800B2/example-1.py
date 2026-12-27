"""US9488800B2/example-1: wide-angle lens, 14 elements, 24.26 mm, f/4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 24.26 / 4.95
HALF_FIELD = 52.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.008, 5.75, (1.7725, 49.6)),  # 1
    (87.2, 0.16, None),
    (29.865, 1.68, (1.95906, 17.5)),
    (15.831, 6.55, None),
    (38.477, 1.3, (1.883, 40.8)),  # 5
    (16.232, 3.88, None),
    (53.808, 1.21, (1.883, 40.8)),
    (27.161, 1.94, None),
    (133.93, 19.98, (1.51742, 52.4)),
    (-25.333, 0.16, None),  # 10
    (-55.977, 4.59, (1.6516, 58.5)),
    (19.958, 0.17, None),
    (22.48, 6.07, (1.84666, 23.9)),
    (-11.127, 1.01, (1.8081, 22.8)),
    (-84.935, 2.71, None),  # 15
    (INF, 11.86, None),  # 16: stop
    (-314.75, 1.0, (1.804, 46.6)),
    (75.464, 0.16, None),
    (26.324, 5.98, (1.54814, 45.8)),
    (-49.905, 0.2, None),  # 20
    (114.38, 1.13, (2.00069, 25.5)),
    (18.06, 12.65, (1.497, 81.6)),
    (-15.408, 1.25, (1.883, 40.8)),
    (-34.861, 0.18, None),
    (-71.558, 5.16, (1.618, 63.4)),  # 25
    (-25.648, 57.0, None),
    (INF, 1.74, (1.5168, 64.2)),
    (INF, 2.837361, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9488800B2/example-1")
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
