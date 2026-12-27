"""US12831104B2/example-1: camera lens, 15 elements, 87 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 87 / 1.42
HALF_FIELD = 14.1425

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.6342, 5.43, (1.9591, 17.47)),  # 1
    (132.1539, 0.116, None),
    (55.3642, 5.244, (2.001, 29.13)),
    (89.6665, 0.1, None),
    (40.4445, 8.778, (1.5503, 75.49)),  # 5
    (140.0, 1.2, (1.8548, 24.8)),
    (29.5861, 5.36, None),
    (63.3783, 1.2, (1.9229, 20.88)),
    (31.8132, 0.1, None),
    (31.2943, 8.078, (1.7292, 54.67)),  # 10
    (237.3897, 2.787, None),
    (INF, 1.5, None),  # 12: stop
    (438.34, 1.2, (1.5163, 64.14)),
    (38.4472, 19.979, None),
    (-65.9934, 1.2, (1.7783, 23.91)),  # 15
    (39.9168, 8.673, (1.804, 46.53)),
    (-723.3882, 0.1, None),
    (70.0, 9.587, (1.816, 46.62)),
    (-124.9732, 0.1, None),
    (135.5192, 4.257, (1.9591, 17.47)),  # 20
    (-631.3761, 2.293, None),
    (-255.5306, 1.2, (1.6989, 30.13)),
    (1196.1373, 10.82, None),
    (148.6618, 10.553, (1.9591, 17.47)),
    (-40.7482, 1.0, (1.8929, 20.36)),  # 25
    (-348.6817, 5.247, None),
    (-43.6865, 1.2, (1.7783, 23.91)),
    (-175.9036, 9.113, None),
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 0.996913, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-1")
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
