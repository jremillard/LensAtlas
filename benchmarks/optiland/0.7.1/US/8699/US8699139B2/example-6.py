"""US8699139B2/example-6: telephoto lens, 17 elements, 123.368 mm, f/2.5. Optiland 0.7.1.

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
EPD = 123.368 / 2.5
HALF_FIELD = 9.205

ROWS = [  # radius, thickness, (index, Abbe number)
    (405.041, 9.097, (1.80611, 40.73)),  # 1
    (156.417, 3.728, None),
    (155.618, 24.748, (1.618, 63.39)),
    (-857.374, 6.801, None),
    (186.181, 12.0, (1.48749, 70.44)),  # 5
    (309.654, 113.675, None),
    (256.321, 3.0, (1.497, 81.6)),
    (59.703, 17.391, None),
    (-234.063, 4.091, (1.43875, 94.93)),
    (91.678, 2.551, None),  # 10
    (76.247, 6.003, (1.7859, 43.93)),
    (128.8, 12.667, None),
    (-70.916, 3.0, (1.62588, 35.74)),
    (748.04, 7.638, None),
    (7853.503, 6.743, (1.883, 40.8)),  # 15
    (-97.25, 5.274, None),
    (-80.11, 3.0, (1.56732, 42.84)),
    (374.88, 7.129, None),
    (-171.097, 5.037, (1.834, 37.34)),
    (-120.06, 2.5, None),  # 20
    (180.013, 5.813, (1.834, 37.34)),
    (-279.425, 2.446, None),
    (INF, 65.629, None),  # 23: stop
    (-103.526, 3.0, (1.7859, 43.93)),
    (145.622, 3.452, None),  # 25
    (294.044, 9.82, (1.43875, 94.93)),
    (-92.393, 0.1, None),
    (103.897, 12.666, (1.497, 81.6)),
    (-188.849, 15.062, None),
    (137.442, 4.5, (1.7859, 43.93)),  # 30
    (73.471, 3.541, None),
    (85.544, 10.0, (1.497, 81.6)),
    (-414.097, 20.158, None),
    (278.849, 10.0, (1.497, 81.6)),
    (-284.343, 26.089, None),  # 35
    (INF, 116.5, (1.5168, 64.19)),
    (INF, 5.0, None),
    (INF, 3.0, (1.48749, 70.44)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8699139B2/example-6")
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
