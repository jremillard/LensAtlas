"""US9297984B2/example-7: telephoto lens, 12 elements, 293.998 mm, f/4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 293.998 / 4.06
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (210.94, 7.5, (1.497, 81.54)),  # 1
    (-594.912, 0.3, None),
    (84.134, 12.0, (1.497, 81.54)),
    (-376.138, 0.5, None),
    (-435.916, 3.5, (1.883, 40.76)),  # 5
    (571.205, 43.11, None),
    (INF, 0.0, None),  # 7: stop
    (54.718, 2.5, (1.8402, 33.38)),
    (35.511, 9.24, (1.497, 81.54)),
    (113.892, 7.0, None),  # 10
    (INF, 3.5, None),
    (204.348, 5.98, (1.8081, 22.76)),
    (-112.102, 2.57, (1.883, 40.76)),
    (50.433, 15.0, None),
    (55.276, 5.39, (1.497, 81.54)),  # 15
    (-447.25, 2.0, None),
    (80.0, 2.0, (1.54711, 53)),
    (32.225, 4.0, (1.85818, 27.52)),
    (36.616, 5.209, None),
    (-570.008, 1.0, (1.497, 81.55)),  # 20
    (34.412, 52.046, None),
    (77.042, 4.5, (1.497, 81.55)),
    (-77.403, 34.738974, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9297984B2/example-7")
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
