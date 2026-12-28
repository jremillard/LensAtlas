"""US11307394B2/embodiment-3: telephoto lens, 13 elements, 392.56 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 392.56 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (228.353, 17.18, (1.53172, 48.8)),  # 1
    (-690.036, 75.0, None),
    (132.954, 18.75, (1.43387, 95.1)),
    (-198.648, 0.41, None),
    (-194.953, 4.3, (1.738, 32.3)),  # 5
    (159.944, 0.4, None),
    (76.884, 14.26, (1.43387, 95.1)),
    (395.372, 18.31, None),
    (54.395, 5.42, (1.92286, 18.9)),
    (72.984, 3.0, (1.85478, 24.8)),  # 10
    (42.257, 13.64, None),
    (INF, 49.72, None),  # 12: stop
    (69.803, 4.76, (1.59522, 67.7)),
    (629.692, 2.0, None),
    (84.829, 3.8, (1.84666, 23.8)),  # 15
    (-99.602, 1.71, (1.834, 37.2)),
    (39.209, 3.21, None),
    (-125.839, 1.63, (1.883, 40.8)),
    (85.402, 52.89, None),
    (196.775, 5.98, (1.6134, 44.3)),  # 20
    (-232.744, 0.2, None),
    (108.072, 12.43, (1.6134, 44.3)),
    (-78.068, 2.2, (1.8081, 22.8)),
    (-157.126, 59.99, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307394B2/embodiment-3")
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
