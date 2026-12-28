"""US11415813B2/example-4: camera lens, 16 elements, 80.11 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 80.11 / 2.9
HALF_FIELD = 15.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (-530.713, 3.23, (1.95375, 32.3)),  # 1
    (-109.904, 0.27, None),
    (55.15, 4.13, (1.72916, 54.7)),
    (569.534, 2.24, None),
    (-133.308, 1.48, (1.84666, 23.8)),  # 5
    (44.47, 2.4, None),
    (65.506, 1.48, (1.963, 24.1)),
    (46.224, 4.67, (1.497, 81.5)),
    (-98.795, 1.46, None),
    (39.019, 3.16, (1.863, 41.5)),  # 10
    (283.687, 2.42, None),
    (-272.434, 1.17, (1.91082, 35.3)),
    (37.118, 2.38, None),
    (-126.26, 1.0, (1.883, 40.8)),
    (28.414, 3.74, (1.92286, 18.9)),  # 15
    (-10767.93, 19.21, None),
    (INF, 1.48, None),  # 17: stop
    (90.766, 4.12, (1.72916, 54.7)),
    (-49.592, 0.2, None),
    (52.638, 6.2, (1.618, 63.4)),  # 20
    (-22.652, 1.73, (1.74077, 27.8)),
    (-66.439, 1.64, None),
    (-51.024, 4.39, (2.0033, 28.3)),
    (-22.059, 1.1, (1.726, 53.6)),
    (61.612, 25.35, None),  # 25
    (-19.244, 1.5, (1.92286, 18.9)),
    (-115.942, 1.85, None),
    (431.043, 6.44, (1.83481, 42.7)),
    (-36.89, 13.72, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11415813B2/example-4")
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
