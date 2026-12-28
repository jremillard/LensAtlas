"""US8941921B2/example-1: telephoto lens, 15 elements, 132.9 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 132.9 / 1.8
HALF_FIELD = 9.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (218.5583, 7.0, (1.618, 63.37)),  # 1
    (-540.2614, 0.2, None),
    (103.9713, 7.0, (1.618, 63.37)),
    (438.0518, 0.2, None),
    (70.4602, 12.0, (1.49782, 82.51)),  # 5
    (-296.9672, 3.0, (1.834807, 42.72)),
    (138.0366, 9.005, None),
    (62.1858, 2.5, (1.800999, 34.96)),
    (38.2633, 12.0, (1.49782, 82.51)),
    (-456.2726, 3.0, None),  # 10
    (-496.4748, 2.5, (1.58313, 59.39)),
    (45.5419, 4.281, None),
    (357.564, 4.0, (1.84666, 23.78)),
    (-110.4606, 2.0, (1.658441, 50.89)),
    (46.8715, 15.123, None),  # 15
    (INF, 2.0, None),  # 16: stop
    (173.9463, 2.0, (1.72825, 28.46)),
    (35.3526, 7.5, (1.834807, 42.72)),
    (-111.2682, 2.0, None),
    (-166.6361, 4.0, (1.84666, 23.78)),  # 20
    (-42.0037, 1.5, (1.667551, 41.96)),
    (44.0612, 7.964, None),
    (55.3579, 7.5, (1.834807, 42.72)),
    (-50.6631, 2.0, (1.84666, 23.78)),
    (-1557.1808, 42.226665, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941921B2/example-1")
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
