"""US8503096B2/example-6: camera lens, 7 elements, 26.263 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 26.263 / 1.86
HALF_FIELD = 22.9788

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.9096, 3.4876, (1.83481, 42.7)),  # 1
    (73.3167, 0.15, None),
    (19.6071, 1.0, (1.48749, 70.4)),
    (9.2446, 5.3859, None),
    (INF, 5.4789, None),  # 5: stop
    (-8.7766, 0.72, (1.74463, 25.4)),
    (-133.0014, 4.3238, (1.883, 40.8)),
    (-12.7051, 0.15, None),
    (92.0218, 2.988, (1.83481, 42.7)),
    (-34.0747, 1.51, None),  # 10
    (109.1233, 0.8024, (1.69419, 27.6)),
    (19.1924, 6.6985, None),
    (30.6859, 4.1208, (1.7725, 49.6)),
    (-88.8159, 19.846721, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8503096B2/example-6")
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
