"""US8699139B2/example-9: camera lens, 17 elements, 57.378 mm, f/2.5. Optiland 0.7.1.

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
EPD = 57.378 / 2.5
HALF_FIELD = 19.216

ROWS = [  # radius, thickness, (index, Abbe number)
    (706.051, 11.2, (1.5168, 64.19)),  # 1
    (-904.832, 0.1, None),
    (197.289, 5.4, (1.497, 81.6)),
    (57.786, 15.0, None),
    (601.406, 4.5, (1.497, 81.6)),  # 5
    (81.135, 13.381, None),
    (-188.618, 5.0, (1.497, 81.6)),
    (182.996, 41.675, None),
    (20989.467, 4.0, (1.64769, 33.84)),
    (125.006, 2.56, None),  # 10
    (130.05, 15.0, (1.63854, 55.44)),
    (-111.579, 53.438, None),
    (-94.505, 3.8, (1.63854, 55.44)),
    (167.256, 3.496, None),
    (224.553, 10.641, (1.497, 81.6)),  # 15
    (-129.366, 1.811, None),
    (252.953, 12.0, (1.497, 81.6)),
    (-108.487, 94.453, None),
    (INF, 4.5, None),  # 19: stop
    (-246.821, 5.0, (1.497, 81.6)),  # 20
    (94.905, 3.173, None),
    (91.857, 11.593, (1.80611, 40.73)),
    (-1368.739, 64.133, None),
    (-67.995, 3.7, (1.883, 40.8)),
    (165.718, 2.109, None),  # 25
    (153.074, 10.135, (1.497, 81.6)),
    (-105.856, 0.3, None),
    (169.156, 12.0, (1.497, 81.6)),
    (-99.856, 0.3, None),
    (286.174, 3.5, (1.8042, 46.5)),  # 30
    (71.348, 4.452, None),
    (85.509, 12.0, (1.497, 81.6)),
    (-244.577, 1.0, None),
    (134.833, 8.951, (1.497, 81.6)),
    (-291.926, 19.466, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-9")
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
