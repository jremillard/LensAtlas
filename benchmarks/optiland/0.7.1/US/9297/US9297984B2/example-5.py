"""US9297984B2/example-5: telephoto lens, 17 elements, 294.001 mm, f/4.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 294.001 / 4.13
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (5625.628, 6.5, (1.48749, 70.23)),  # 1
    (-170.513, 10.239, None),
    (112.896, 11.5, (1.497, 81.54)),
    (-142.063, 0.0, None),
    (-142.063, 2.0, (1.83481, 42.71)),  # 5
    (-4106.011, 30.703, None),
    (39.797, 2.0, (1.8, 29.84)),
    (30.739, 13.0, (1.43875, 94.93)),
    (3647.532, 10.762, None),
    (INF, 3.5, None),  # 10
    (223.808, 4.035, (1.84666, 23.78)),
    (-90.924, 2.0, (1.741, 52.64)),
    (54.535, 4.0, None),
    (INF, 2.0, None),
    (-207.922, 1.5, (1.7725, 49.6)),  # 15
    (93.506, 3.26, None),
    (INF, 2.0, None),  # 17: stop
    (-89.208, 2.272, (1.84666, 23.78)),
    (-44.367, 0.1, None),
    (-60.388, 0.9, (1.603, 65.44)),  # 20
    (45.487, 5.0, None),
    (95.019, 5.514, (1.59551, 39.24)),
    (-28.041, 0.271, None),
    (-27.918, 1.0, (1.84666, 23.78)),
    (-78.889, 4.503, None),  # 25
    (64.045, 4.0, (1.497, 81.54)),
    (-94.092, 6.0, None),
    (200.994, 2.3, (1.84666, 23.78)),
    (-82.706, 0.1, None),
    (-82.956, 0.9, (1.7725, 49.6)),  # 30
    (34.659, 32.582, None),
    (61.636, 4.276, (1.58267, 46.42)),
    (-76.839, 0.1, None),
    (-157.236, 0.8, (1.84666, 23.78)),
    (187.822, 48.997253, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9297984B2/example-5")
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
