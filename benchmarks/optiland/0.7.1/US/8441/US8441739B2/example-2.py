"""US8441739B2/example-2: camera lens, 20 elements, 71.4 mm, f/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 71.4 / 4.2
HALF_FIELD = 17.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (119.0272, 2.5, (1.850239, 32.28)),  # 1
    (68.7833, 8.8, (1.49782, 82.52)),
    (-1818.7811, 0.1, None),
    (64.3055, 8.5, (1.49782, 82.52)),
    (11508.865, 1.84, None),  # 5
    (-379.9571, 2.0, (1.834686, 41.78)),
    (41.3382, 5.2354, None),
    (-83.4183, 1.8, (1.496012, 70.17)),
    (41.6721, 4.8071, (1.84666, 23.78)),
    (-256.8116, 1.7266, None),  # 10
    (-64.7335, 1.8, (1.816, 46.62)),
    (299.1015, 25.924, None),
    (83.7734, 2.0, (1.834, 37.16)),
    (37.7766, 6.6162, (1.667767, 57.98)),
    (-74.3595, 16.066, None),  # 15
    (-41.1604, 2.5, (1.774638, 33.11)),
    (-32.5471, 2.0, (1.688932, 30.87)),
    (-54.8952, 12.762, None),
    (INF, 0.0, None),  # 19: stop
    (45.9764, 4.6261, (1.718637, 51.17)),  # 20
    (-165.7976, 0.1, None),
    (31.4873, 4.5489, (1.49782, 82.52)),
    (-151.4615, 2.0, (1.85026, 32.35)),
    (34.3531, 14.215, None),
    (INF, 2.0, None),  # 25
    (98.7847, 3.6116, (1.775455, 23.76)),
    (-36.5164, 1.6, (1.696797, 55.52)),
    (57.3439, 2.5204, None),
    (-222.2566, 1.6, (1.841287, 29.7)),
    (45.4216, 1.7957, None),  # 30
    (INF, 1.5, None),
    (55.9523, 3.9, (1.512753, 64.87)),
    (-95.7605, 0.1, None),
    (70.3942, 3.9, (1.512367, 64.95)),
    (-128.2012, 5.0, None),  # 35
    (-32.2481, 1.9, (1.800999, 34.96)),
    (-48.1025, 52.859469, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8441739B2/example-2")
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
