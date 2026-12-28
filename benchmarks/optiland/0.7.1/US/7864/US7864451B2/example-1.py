"""US7864451B2/example-1: camera lens, 15 elements, 100 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 100 / 2.92
HALF_FIELD = 12.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (131.951, 5.7, (1.72916, 54.7)),  # 1
    (-125.378, 0.15, None),
    (44.495, 5.2, (1.72916, 54.7)),
    (319.495, 1.58, None),
    (-182.557, 1.8, (1.801, 35)),  # 5
    (40.762, 0.78, None),
    (38.343, 5.78, (1.497, 81.5)),
    (-140.691, 1.31, None),
    (-248.519, 1.4, (1.72047, 34.7)),
    (27.422, 4.3, None),  # 10
    (-74.738, 1.31, (1.53172, 48.8)),
    (29.897, 4.4, (1.84666, 23.9)),
    (1984.002, 21.73, None),
    (INF, 2.14, None),
    (INF, 3.53, None),  # 15: stop
    (-64.028, 2.12, (1.801, 35)),
    (-49.358, 18.54, None),
    (124.805, 3.85, (1.618, 63.4)),
    (-69.793, 0.48, None),
    (62.29, 5.28, (1.72916, 54.7)),  # 20
    (-58.324, 1.93, (1.84666, 23.9)),
    (177.251, 3.0, None),
    (-252.715, 2.89, (1.84666, 23.9)),
    (-68.669, 1.44, (1.71999, 50.2)),
    (41.129, 6.97, None),  # 25
    (-57.78, 2.41, (1.6134, 44.3)),
    (-162.955, 0.15, None),
    (79.421, 4.4, (1.7432, 49.3)),
    (-134.415, 48.35, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7864451B2/example-1")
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
