"""US9519124B2/example-3: telephoto lens, 16 elements, 293.995 mm, f/4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 293.995 / 4.09
HALF_FIELD = 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.359, 11.0, (1.56384, 60.67)),  # 1
    (496.674, 2.0, (1.804, 46.57)),
    (230.397, 45.646, None),
    (80.537, 2.0, (1.8044, 39.59)),
    (46.639, 10.0, (1.43875, 94.93)),  # 5
    (-6216.208, 1.0, None),
    (48.292, 10.2, (1.43875, 94.93)),
    (-125.888, 2.0, (1.7725, 49.6)),
    (77.753, 7.28, None),
    (124.265, 3.3, (1.80518, 25.42)),  # 10
    (381.882, 18.441, None),
    (INF, 11.453, None),  # 12: stop
    (416.644, 2.6, (1.834, 37.16)),
    (-108.782, 0.1, None),
    (-108.782, 0.9, (1.755, 52.32)),  # 15
    (32.799, 21.439, None),
    (34.015, 1.0, (1.84666, 23.78)),
    (26.729, 5.5, (1.48749, 70.23)),
    (-122.308, 4.3, None),
    (127.546, 3.6, (1.84666, 23.78)),  # 20
    (-41.985, 0.1, None),
    (-41.985, 0.9, (1.7725, 49.6)),
    (24.3, 4.242, None),
    (-56.817, 0.8, (1.762, 40.1)),
    (133.001, 3.3, None),  # 25
    (64.75, 5.5, (1.59522, 67.74)),
    (-68.082, 1.78, None),
    (40.392, 5.0, (1.64, 60.08)),
    (118.421, 43.203973, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9519124B2/example-3")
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
