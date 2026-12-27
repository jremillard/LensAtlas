"""US8503096B2/example-5: camera lens, 7 elements, 50 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 50 / 1.85
HALF_FIELD = 12.0593

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.3911, 8.7, (1.86727, 41.4)),  # 1
    (106.0505, 0.3, None),
    (22.3412, 1.96, (1.60227, 34.4)),
    (15.1948, 11.1202, None),
    (INF, 5.75, None),  # 5: stop
    (-18.2099, 1.15, (1.79315, 23.8)),
    (45.7864, 1.4908, None),
    (63.0585, 6.454, (1.883, 40.8)),
    (-24.2775, 0.1, None),
    (49.1947, 4.9, (1.883, 40.8)),  # 10
    (1674.4305, 2.5, None),
    (-220.097, 0.98, (1.60463, 34.1)),
    (23.5913, 11.6581, None),
    (78.4936, 3.2966, (1.883, 40.8)),
    (-51.5684, 25.618224, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8503096B2/example-5")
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
