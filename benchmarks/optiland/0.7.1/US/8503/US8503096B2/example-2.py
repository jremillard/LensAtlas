"""US8503096B2/example-2: camera lens, 7 elements, 30.036 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.036 / 1.85
HALF_FIELD = 19.4978

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.3006, 3.93, (1.83481, 42.7)),  # 1
    (89.4649, 0.15, None),
    (16.073, 1.0451, (1.50846, 56.3)),
    (9.7227, 5.5268, None),
    (INF, 4.5341, None),  # 5: stop
    (-11.0948, 0.7, (1.78045, 24.1)),
    (60.9912, 0.92, None),
    (85.1352, 3.7775, (1.883, 40.8)),
    (-15.843, 0.1, None),
    (56.4831, 2.8, (1.883, 40.8)),  # 10
    (-56.0334, 1.5, None),
    (-455.8043, 0.8053, (1.67347, 28.7)),
    (18.0168, 6.98, None),
    (50.8554, 3.9051, (1.883, 40.8)),
    (-41.0073, 18.404867, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8503096B2/example-2")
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
