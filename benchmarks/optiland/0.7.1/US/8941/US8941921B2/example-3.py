"""US8941921B2/example-3: telephoto lens, 16 elements, 132.3 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 132.3 / 1.8
HALF_FIELD = 9.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (99.8339, 11.0, (1.603001, 65.46)),  # 1
    (-592.6523, 0.2, None),
    (84.1919, 13.0, (1.49782, 82.51)),
    (-203.6824, 3.0, (1.6727, 32.11)),
    (331.1476, 0.2, None),  # 5
    (59.7075, 3.0, (1.834807, 42.72)),
    (32.0183, 14.0, (1.618, 63.37)),
    (129.9551, 5.19, None),
    (-417.2325, 2.5, (1.804, 46.57)),
    (74.2498, 1.659, None),  # 10
    (141.2688, 5.0, (1.84666, 23.78)),
    (-201.1402, 2.0, (1.603001, 65.46)),
    (42.5251, 17.021, None),
    (INF, 2.0, None),  # 14: stop
    (156.9902, 1.8, (1.90366, 31.27)),  # 15
    (30.0, 8.0, (1.816, 46.62)),
    (-234.0935, 2.0, None),
    (403.6661, 5.0, (2.00069, 25.45)),
    (-56.0817, 1.5, (1.548141, 45.79)),
    (34.7886, 6.892, None),  # 20
    (-37.108, 1.5, (1.548141, 45.79)),
    (-545.2217, 7.499, None),
    (97.2472, 6.0, (1.603001, 65.46)),
    (-48.6236, 0.1, None),
    (74.0949, 8.0, (1.49782, 82.51)),  # 25
    (-40.5063, 2.0, (1.61293, 36.96)),
    (-788.8992, 42.437936, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941921B2/example-3")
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
