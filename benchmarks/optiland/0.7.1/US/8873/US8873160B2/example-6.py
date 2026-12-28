"""US8873160B2/example-6: telephoto lens, 13 elements, 59.75 mm, f/3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 59.75 / 3.34
HALF_FIELD = 10.605

ROWS = [  # radius, thickness, (index, Abbe number)
    (-384.561, 4.5, (1.6696, 32.12)),  # 1
    (-41.352, 0.1, None),
    (50.72, 3.59, (1.64418, 58.12)),
    (-231.483, 1.3, None),
    (-42.09, 1.6, (1.84666, 23.78)),  # 5
    (-1306.032, 0.1, None),
    (24.583, 4.06, (1.48801, 70.2)),
    (-75.294, 0.14, None),
    (-60.714, 1.2, (1.73719, 53.62)),
    (15.727, 3.02, None),  # 10
    (-40.972, 1.2, (1.64522, 33.44)),
    (15.858, 3.07, (1.85923, 28.25)),
    (-58.365, 6.24, None),
    (INF, 6.06, None),  # 14: stop
    (86.122, 2.96, (1.48824, 70.17)),  # 15
    (-43.966, 0.1, None),
    (196.25, 4.0, (1.68207, 56.44)),
    (-16.094, 1.2, (1.84666, 23.78)),
    (-34.37, 4.05, None),
    (42.804, 1.2, (1.55281, 63.79)),  # 20
    (14.435, 23.74, None),
    (-25.188, 1.2, (1.50883, 67.82)),
    (57.077, 4.5, (1.76703, 48.11)),
    (-26.093, 21.45, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-6")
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
