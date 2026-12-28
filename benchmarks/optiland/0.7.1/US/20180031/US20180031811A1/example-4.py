"""US20180031811A1/example-4: telephoto lens, 17 elements, 587.8 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 587.8 / 4.08
HALF_FIELD = 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1200.5127, 5.0, (1.5168, 63.88)),  # 1
    (1199.6476, 1.0, None),
    (225, 16.4, (1.43385, 95.25)),
    (-1939.6468, 80.0, None),
    (161.4252, 16.6, (1.43385, 95.25)),  # 5
    (-625.3189, 2.15, None),
    (-566.2858, 6.0, (1.61266, 44.46)),
    (350.3515, 104.8, None),
    (70.3762, 3.5, (1.7725, 49.62)),
    (47.5154, 10.8, (1.49782, 82.57)),  # 10
    (243.3331, 17.545, None),
    (INF, 3.0, (1.92286, 20.88)),
    (-206.782, 2.5, (1.83481, 42.73)),
    (82.7523, 45.385, None),
    (INF, 13.2, None),  # 15: stop
    (125.8462, 1.8, (1.90265, 35.73)),
    (46.604, 6.0, (1.59319, 67.9)),
    (-146.6583, 10.0, None),
    (-252.0989, 3.2, (1.78472, 25.72)),
    (-68.001, 2.0, (1.49782, 82.57)),  # 20
    (67.9727, 1.7, None),
    (INF, 1.8, (1.816, 46.59)),
    (75.4444, 4.5, None),
    (46.959, 7.4, (1.61266, 44.46)),
    (-46.959, 1.15, None),  # 25
    (-46.224, 1.7, (1.92286, 20.88)),
    (-75.1558, 7.4, None),
    (-59.2874, 2.45, (1.59319, 67.9)),
    (42.619, 1.95, None),
    (51.7215, 5.4, (1.67003, 47.14)),  # 30
    (-154.5582, 6.15, None),
    (INF, 1.5, (1.5168, 63.88)),
    (INF, 75.12, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle):
    lens = Optic("US20180031811A1/example-4")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
