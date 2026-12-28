"""US11500175B2/example-1: telephoto lens, 13 elements, 131 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 131 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (193.557, 7.0, (1.618, 63.4)),  # 1
    (-361.412, 0.15, None),
    (91.656, 6.0, (1.618, 63.4)),
    (237.665, 0.15, None),
    (57.624, 15.3, (1.43875, 94.7)),  # 5
    (-144.282, 2.7, (1.8, 29.8)),
    (190.514, 0.15, None),
    (46.988, 6.9, (1.497, 81.5)),
    (116.289, 1.9, None),
    (136.733, 3.4, (1.95906, 17.5)),  # 10
    (971.695, 0.1, None),
    (110.549, 2.0, (1.8042, 46.5)),
    (34.395, 5.9, None),
    (-970.336, 1.8, (1.72916, 54.7)),
    (41.116, 12.35, None),  # 15
    (INF, 27.2, None),  # 16: stop
    (572.156, 1.8, (1.85478, 24.8)),
    (46.877, 6.7, (1.76385, 48.5)),
    (-345.228, 0.15, None),
    (84.551, 5.6, (1.90043, 37.4)),  # 20
    (-160.008, 12.8, None),
    (-142.632, 5.8, (1.5927, 35.3)),
    (-38.358, 1.9, (1.53172, 48.8)),
    (146.61, 27.26, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11500175B2/example-1")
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
