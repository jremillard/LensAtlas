"""US9158096B2/table-7: telephoto lens, 10 elements, 44.8 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 44.8 / 1.8
HALF_FIELD = 6.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.937, 1.0, (1.816, 46.6)),  # 1
    (20.952, 0.353, None),
    (21.681, 6.007, (1.48749, 70.4)),
    (-731.612, 0.2, None),
    (26.806, 3.62, (1.497, 81.6)),  # 5
    (76.588, 0.2, None),
    (15.104, 6.598, (1.497, 81.6)),
    (24814.531, 1.952, None),
    (695.831, 1.0, (1.60342, 38)),
    (9.972, 2.959, None),  # 10
    (13.841, 2.68, (1.7725, 49.6)),
    (88.709, 2.0, None),
    (51.14, 1.957, (1.84666, 23.8)),
    (-18.273, 0.968, (1.8061, 40.7)),
    (9.042, 3.631, None),  # 15
    (INF, 1.886, None),  # 16: stop
    (-192.643, 0.8, (1.72825, 28.3)),
    (14.243, 2.025, (1.744, 44.9)),
    (-23.149, 7.5, None),
    (INF, 1.1, (1.51633, 64.1)),  # 20
    (INF, 2.335766, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9158096B2/table-7")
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
