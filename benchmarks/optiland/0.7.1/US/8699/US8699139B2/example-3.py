"""US8699139B2/example-3: telephoto lens, 17 elements, 121.169 mm, f/2.5. Optiland 0.7.1.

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
EPD = 121.169 / 2.5
HALF_FIELD = 9.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (586.124, 9.097, (1.80611, 40.73)),  # 1
    (159.706, 30.808, None),
    (176.143, 24.748, (1.497, 81.6)),
    (-420.711, 6.801, None),
    (182.734, 13.079, (1.56384, 60.82)),  # 5
    (1105.955, 99.206, None),
    (256.321, 3.009, (1.497, 81.6)),
    (55.92, 17.391, None),
    (-318.564, 4.091, (1.497, 81.6)),
    (91.114, 2.656, None),  # 10
    (72.153, 6.003, (1.7859, 43.93)),
    (138.082, 13.896, None),
    (-82.586, 3.0, (1.497, 81.6)),
    (-592.229, 3.354, None),
    (-383.018, 3.989, (1.80611, 40.73)),  # 15
    (-143.091, 4.359, None),
    (-80.437, 3.0, (1.6727, 32.17)),
    (234.192, 22.038, None),
    (1228.609, 6.0, (1.834, 37.34)),
    (-138.589, 2.5, None),  # 20
    (210.846, 5.813, (1.834, 37.34)),
    (-603.364, 0.324, None),
    (INF, 65.629, None),  # 23: stop
    (-107.928, 5.0, (1.7859, 43.93)),
    (139.102, 2.256, None),  # 25
    (138.783, 10.6, (1.497, 81.6)),
    (-105.539, 0.851, None),
    (119.023, 12.666, (1.497, 81.6)),
    (-211.197, 1.492, None),
    (359.404, 4.5, (1.7859, 43.93)),  # 30
    (74.919, 3.837, None),
    (85.099, 13.0, (1.497, 81.6)),
    (-264.567, 57.669, None),
    (114.213, 10.0, (1.497, 81.6)),
    (INF, 22.003, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-3")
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
