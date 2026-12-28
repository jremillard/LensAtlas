"""US9519124B2/example-4: telephoto lens, 18 elements, 293.997 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 293.997 / 4.08
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (200.204, 6.5, (1.48749, 70.23)),  # 1
    (9652.008, 8.7, None),
    (63.0, 12.0, (1.48749, 70.23)),
    (3218.044, 2.0, (1.7725, 49.6)),
    (235.889, 26.2, None),  # 5
    (61.098, 2.0, (1.8044, 39.59)),
    (35.228, 10.0, (1.43875, 94.93)),
    (627.672, 1.15, None),
    (43.917, 7.3, (1.43875, 94.93)),
    (-180.158, 2.0, (1.755, 52.32)),  # 10
    (54.327, 4.1, None),
    (1178.201, 3.5, (1.84666, 23.78)),
    (-236.625, 12.2, None),
    (INF, 9.501, None),  # 14: stop
    (373.021, 2.2, (1.84666, 23.78)),  # 15
    (-431.226, 0.1, None),
    (-431.226, 0.9, (1.755, 52.32)),
    (28.506, 16.859, None),
    (26.482, 1.0, (1.92286, 18.9)),
    (20.008, 4.9, (1.57135, 52.95)),  # 20
    (49.324, 3.0, None),
    (550.613, 3.3, (1.84666, 23.78)),
    (-28.366, 0.1, None),
    (-28.366, 0.9, (1.7725, 49.6)),
    (35.172, 3.848, None),  # 25
    (-44.584, 0.8, (1.72916, 54.68)),
    (-505.483, 3.3, None),
    (92.99, 5.0, (1.6398, 34.46)),
    (-41.237, 13.53, None),
    (80.683, 8.1, (1.53172, 48.84)),  # 30
    (-41.265, 1.5, (1.92286, 18.9)),
    (-101.115, 32.898112, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9519124B2/example-4")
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
