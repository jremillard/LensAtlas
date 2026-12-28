"""US10228534B2/example-4: telephoto lens, 15 elements, 584.99 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 584.99 / 4.12
HALF_FIELD = 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (303.5, 14.27, (1.48749, 70.2)),  # 1
    (-1119.197, 125.0, None),
    (133.848, 18.28, (1.43387, 95.1)),
    (-278.409, 1.0, None),
    (-272.653, 4.45, (1.673, 38.1)),  # 5
    (341.744, 7.63, None),
    (85.208, 13.41, (1.43387, 95.1)),
    (451.394, 1.0, None),
    (68.525, 5.0, (1.51742, 52.4)),
    (52.234, 22.54, None),  # 10
    (477.269, 7.06, (1.80809, 22.8)),
    (-180.144, 2.6, (1.85025, 30.1)),
    (158.963, 51.04, None),
    (INF, 6.99, None),  # 14: stop
    (1790.868, 1.9, (1.83481, 42.7)),  # 15
    (53.608, 8.55, (1.59522, 67.7)),
    (-120.253, 17.05, None),
    (99.47, 4.03, (1.80518, 25.4)),
    (-110.952, 1.62, (1.62299, 58.2)),
    (41.547, 4.33, None),  # 20
    (-68.903, 1.57, (1.7725, 49.6)),
    (209.179, 3.12, None),
    (99.162, 3.52, (1.738, 32.3)),
    (-277.851, 48.07, None),
    (161.753, 6.28, (1.738, 32.3)),  # 25
    (-73.339, 1.9, (1.92286, 18.9)),
    (-283.372, 93.89, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-4")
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
