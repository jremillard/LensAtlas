"""US8427762B2/example-5: telephoto lens, 14 elements, 196 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 196 / 2.05
HALF_FIELD = 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (244.543, 5.32, (1.80809, 22.8)),  # 1
    (687.255, 11.15, None),
    (94.528, 13.49, (1.55332, 71.7)),
    (549.175, 1.57, None),
    (69.36, 16.6, (1.55332, 71.7)),  # 5
    (-1621.211, 0.24, None),
    (-1485.693, 4.1, (1.65412, 39.7)),
    (54.425, 4.0, None),
    (77.744, 3.5, (1.8061, 33.3)),
    (42.647, 13.11, (1.59282, 68.6)),  # 10
    (143.687, 7.66, None),
    (INF, 6.71, None),  # 12: stop
    (-549.022, 4.48, (1.84666, 23.9)),
    (-213.667, 2.4, (1.51742, 52.4)),
    (54.543, 27.69, None),  # 15
    (191.78, 2.0, (1.84666, 23.9)),
    (34.12, 9.91, (1.83481, 42.7)),
    (-317.293, 2.5, None),
    (-1019.681, 8.6, (1.84666, 23.9)),
    (-35.399, 2.03, (1.8061, 33.3)),  # 20
    (62.163, 8.36, None),
    (72.771, 11.17, (1.834, 37.2)),
    (-39.474, 2.3, (1.804, 46.6)),
    (-638.374, 2.41, None),
    (INF, 2.2, (1.51633, 64.1)),  # 25
    (INF, 50.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427762B2/example-5")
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
