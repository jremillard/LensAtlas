"""US7924511B2/example-9: camera lens, 9 elements, 85 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 85 / 1.45
HALF_FIELD = 14.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.1219, 11.2, (1.603, 65.47)),  # 1
    (383.8573, 0.1, None),
    (43.0298, 7.6, (1.804, 46.58)),
    (65.1701, 4.19, None),
    (168.3702, 2.3, (1.6727, 32.11)),  # 5
    (28.3841, 10.7, None),
    (INF, 14.76993, None),  # 7: stop
    (51.6258, 3.6, (1.795, 45.3)),
    (-11753.424, 3.3, None),
    (-52.1126, 1.5, (1.60342, 38)),  # 10
    (49.5651, 6.0, None),
    (-41.8483, 1.4, (1.64769, 33.79)),
    (62.8163, 7.3, (1.8061, 40.94)),
    (-40.3613, 0.1, None),
    (92.9455, 3.4, (1.6516, 58.54)),  # 15
    (-164.6403, 2.60043, None),
    (306.5836, 2.0, (1.7725, 49.61)),
    (819.5894, 38.110085, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924511B2/example-9")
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
