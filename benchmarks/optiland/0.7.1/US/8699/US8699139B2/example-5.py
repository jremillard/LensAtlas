"""US8699139B2/example-5: telephoto lens, 17 elements, 145.345 mm, f/2.5. Optiland 0.7.1.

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
EPD = 145.345 / 2.5
HALF_FIELD = 7.832

ROWS = [  # radius, thickness, (index, Abbe number)
    (704.229, 9.097, (1.80611, 40.73)),  # 1
    (173.052, 3.331, None),
    (174.326, 24.748, (1.618, 63.39)),
    (-660.394, 6.801, None),
    (162.677, 13.897, (1.497, 81.6)),  # 5
    (578.289, 113.112, None),
    (256.321, 3.0, (1.497, 81.6)),
    (63.705, 17.391, None),
    (-187.808, 4.091, (1.43875, 94.93)),
    (65.177, 12.13, None),  # 10
    (73.139, 6.003, (1.7859, 43.93)),
    (113.891, 11.09, None),
    (-140.96, 4.5, (1.62588, 35.74)),
    (666.353, 9.661, None),
    (1683.008, 7.0, (1.883, 40.8)),  # 15
    (-166.814, 4.34, None),
    (-99.373, 3.0, (1.56732, 42.84)),
    (254.815, 5.803, None),
    (2174.596, 4.246, (1.834, 37.34)),
    (-280.534, 2.5, None),  # 20
    (333.386, 5.813, (1.834, 37.34)),
    (-213.037, 1.587, None),
    (INF, 65.629, None),  # 23: stop
    (-112.728, 4.5, (1.7859, 43.93)),
    (153.446, 2.994, None),  # 25
    (219.744, 9.867, (1.43875, 94.93)),
    (-110.548, 0.826, None),
    (119.567, 12.666, (1.497, 81.6)),
    (-163.347, 31.624, None),
    (144.719, 4.5, (1.7859, 43.93)),  # 30
    (72.687, 5.821, None),
    (82.494, 10.0, (1.497, 81.6)),
    (-342.638, 6.976, None),
    (265.343, 10.0, (1.497, 81.6)),
    (-552.865, 35.63, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-5")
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
