"""US7864451B2/example-2: telephoto lens, 15 elements, 102.76 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 102.76 / 2.92
HALF_FIELD = 11.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (123.939, 5.5, (1.72916, 54.7)),  # 1
    (-129.916, 0.15, None),
    (45.121, 5.0, (1.72916, 54.7)),
    (261.572, 1.58, None),
    (-193.606, 1.8, (1.801, 35)),  # 5
    (40.159, 0.78, None),
    (38.532, 6.0, (1.497, 81.5)),
    (-144.418, 1.31, None),
    (-309.953, 1.4, (1.72047, 34.7)),
    (29.015, 4.4, None),  # 10
    (-68.881, 1.3, (1.53172, 48.8)),
    (32.727, 4.39, (1.84666, 23.9)),
    (-783.124, 22.56, None),
    (INF, 2.14, None),
    (INF, 3.66, None),  # 15: stop
    (-58.005, 2.2, (1.834, 37.2)),
    (-47.059, 18.9, None),
    (109.879, 4.0, (1.618, 63.4)),
    (-76.894, 0.5, None),
    (68.986, 5.48, (1.72916, 54.7)),  # 20
    (-63.781, 2.0, (1.84666, 23.8)),
    (244.721, 3.0, None),
    (-255.687, 3.0, (1.84666, 23.9)),
    (-76.933, 1.5, (1.71999, 50.2)),
    (38.715, 6.04, None),  # 25
    (-89.278, 2.5, (1.6398, 34.5)),
    (-170.526, 0.15, None),
    (52.375, 4.0, (1.7432, 49.3)),
    (268.404, 47.33, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7864451B2/example-2")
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
