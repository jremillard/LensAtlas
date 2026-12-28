"""US8699139B2/example-11: camera lens, 17 elements, 48.278 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 45000.0
STOP = 19
EPD = 48.278 / 2.5
HALF_FIELD = 22.501

ROWS = [  # radius, thickness, (index, Abbe number)
    (317.814, 11.2, (1.5168, 64.19)),  # 1
    (15551.605, 6.617, None),
    (193.793, 5.4, (1.497, 81.6)),
    (64.65, 17.135, None),
    (652.169, 4.5, (1.497, 81.6)),  # 5
    (67.05, 30.905, None),
    (-293.508, 5.0, (1.497, 81.6)),
    (197.781, 48.456, None),
    (-1422.296, 4.0, (1.64769, 33.84)),
    (147.107, 2.599, None),  # 10
    (148.239, 14.988, (1.63854, 55.44)),
    (-112.871, 28.552, None),
    (-132.162, 3.8, (1.63854, 55.44)),
    (179.946, 8.151, None),
    (266.516, 12.0, (1.497, 81.6)),  # 15
    (-205.666, 2.113, None),
    (291.013, 8.848, (1.497, 81.6)),
    (-133.083, 94.077, None),
    (INF, 4.5, None),  # 19: stop
    (-148.387, 5.0, (1.497, 81.6)),  # 20
    (121.964, 7.226, None),
    (103.853, 13.362, (1.80611, 40.73)),
    (-442.381, 60.662, None),
    (-59.834, 3.7, (1.883, 40.8)),
    (252.894, 2.196, None),  # 25
    (225.122, 11.645, (1.497, 81.6)),
    (-83.509, 0.3, None),
    (182.217, 12.0, (1.497, 81.6)),
    (-94.293, 0.3, None),
    (269.442, 3.5, (1.8042, 46.5)),  # 30
    (67.356, 2.902, None),
    (74.603, 12.0, (1.497, 81.6)),
    (-178.972, 1.0, None),
    (124.785, 7.376, (1.497, 81.6)),
    (-4268.611, 19.08, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-11")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(build(0.0))
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
