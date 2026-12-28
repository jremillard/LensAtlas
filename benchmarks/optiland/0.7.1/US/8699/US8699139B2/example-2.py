"""US8699139B2/example-2: telephoto lens, 17 elements, 121.655 mm, f/2.5. Optiland 0.7.1.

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
EPD = 121.655 / 2.5
HALF_FIELD = 9.332

ROWS = [  # radius, thickness, (index, Abbe number)
    (597.232, 9.1, (1.8061, 40.73)),  # 1
    (154.368, 12.459, None),
    (163.107, 24.317, (1.618, 63.38)),
    (-460.893, 6.896, None),
    (180.405, 8.731, (1.48749, 70.45)),  # 5
    (365.567, 108.811, None),
    (256.891, 4.909, (1.497, 81.61)),
    (59.146, 17.526, None),
    (-243.617, 4.176, (1.43875, 94.97)),
    (90.006, 0.612, None),  # 10
    (72.967, 5.925, (1.7859, 43.93)),
    (123.537, 13.481, None),
    (-62.15, 3.184, (1.62588, 35.74)),
    (349.454, 5.137, None),
    (780.092, 7.692, (1.883, 40.8)),  # 15
    (-85.542, 5.952, None),
    (-87.039, 2.783, (1.56732, 42.85)),
    (181.618, 3.682, None),
    (-1054.563, 4.04, (1.834, 37.35)),
    (-209.194, 0.2, None),  # 20
    (134.75, 5.854, (1.834, 37.35)),
    (-410.324, 2.32, None),
    (INF, 65.722, None),  # 23: stop
    (-82.086, 4.664, (1.7859, 43.93)),
    (218.436, 3.473, None),  # 25
    (551.873, 10.148, (1.43875, 94.97)),
    (-85.171, 0.2, None),
    (133.731, 12.285, (1.497, 81.61)),
    (-129.456, 1.938, None),
    (155.119, 6.296, (1.7859, 43.93)),  # 30
    (75.092, 2.799, None),
    (82.02, 12.425, (1.497, 81.61)),
    (-360.58, 13.107, None),
    (127.98, 9.156, (1.497, 81.61)),
    (1173.103, 25.001, None),  # 35
    (INF, 116.5, (1.5168, 64.2)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.45)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-2")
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
