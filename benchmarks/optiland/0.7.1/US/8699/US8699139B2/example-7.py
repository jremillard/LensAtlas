"""US8699139B2/example-7: camera lens, 17 elements, 57.368 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 45000.0
STOP = 23
EPD = 57.368 / 2.5
HALF_FIELD = 19.218

ROWS = [  # radius, thickness, (index, Abbe number)
    (160.948, 10.5, (1.713, 53.93)),  # 1
    (596.64, 0.3, None),
    (138.371, 5.2, (1.497, 81.6)),
    (68.784, 19.413, None),
    (625.945, 4.3, (1.497, 81.6)),  # 5
    (87.138, 13.773, None),
    (-390.095, 3.8, (1.6727, 32.17)),
    (142.422, 27.156, None),
    (-252.725, 4.8, (1.5927, 35.44)),
    (180.608, 31.184, None),  # 10
    (530.682, 10.0, (1.7433, 49.22)),
    (-139.353, 27.985, None),
    (-85.625, 3.8, (1.6485, 53.03)),
    (210.378, 4.542, None),
    (2078.135, 8.5, (1.59282, 68.62)),  # 15
    (-118.471, 0.3, None),
    (170.624, 14.0, (1.497, 81.6)),
    (-106.929, 95.711, None),
    (-423.431, 3.0, (1.497, 81.6)),
    (78.951, 4.764, None),  # 20
    (84.406, 6.969, (1.702, 40.19)),
    (4965.37, 6.98, None),
    (INF, 81.593, None),  # 23: stop
    (-71.918, 3.5, (1.883, 40.76)),
    (219.762, 2.804, None),  # 25
    (274.191, 8.882, (1.497, 81.6)),
    (-89.248, 0.3, None),
    (180.066, 10.42, (1.497, 81.6)),
    (-98.44, 0.3, None),
    (176.448, 3.2, (1.883, 40.76)),  # 30
    (75.818, 2.897, None),
    (82.717, 9.779, (1.497, 81.6)),
    (-501.238, 0.7, None),
    (131.532, 7.722, (1.497, 81.6)),
    (-385.78, 18.662, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.5, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-7")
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
