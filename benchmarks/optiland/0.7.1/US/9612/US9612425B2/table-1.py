"""US9612425B2/table-1: camera lens, 15 elements, 8.252 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 8.252 / 1.44
HALF_FIELD = 34.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.21169, 2.02, (1.83481, 42.71)),  # 1
    (25.3815, 5.87, None),
    (71.17674, 1.91, (1.804, 46.57)),
    (33.7861, 4.15, None),
    (INF, 1.81, (1.8061, 40.92)),  # 5
    (67.24063, 5.0, None),
    (-59.16379, 4.29, (1.8044, 39.59)),
    (-32.05528, 7.87, None),
    (-255.60099, 1.71, (1.497, 81.54)),
    (33.10749, 5.17, None),  # 10
    (606.15871, 9.06, (1.54814, 45.79)),
    (-15.975, 1.51, (1.497, 81.54)),
    (-59.19645, 31.51, None),
    (-35.76696, 1.5, (1.83481, 42.71)),
    (20.66, 6.18, (1.6727, 32.1)),  # 15
    (-43.39848, 4.51, None),
    (INF, 22.7, None),  # 17: stop
    (95.57082, 6.98, (1.48749, 70.23)),
    (-39.89468, 0.51, None),
    (972.70363, 1.9, (1.883, 40.76)),  # 20
    (34.685, 6.83, (1.497, 81.54)),
    (-112.04784, 0.5, None),
    (69.69803, 1.9, (1.883, 40.76)),
    (38.24, 6.0, (1.497, 81.54)),
    (-121.26988, 0.12, None),  # 25
    (36.51943, 5.92, (1.497, 81.54)),
    (-174.02247, 5.0, None),
    (INF, 33.0, (1.60859, 46.44)),
    (INF, 13.2, (1.5168, 64.17)),
    (INF, 5.535, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612425B2/table-1")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
