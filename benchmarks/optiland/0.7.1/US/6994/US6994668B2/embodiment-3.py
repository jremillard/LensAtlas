"""US6994668B2/embodiment-3: wide-angle lens, 6 elements, 1.735 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 15.0
STOP = 6
EPD = 1.735 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 67.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.576, (1.88299, 44.4)),  # 1
    (0.986, 0.368, None),
    (8.054, 1.146, (1.84665, 23.8)),
    (-2.22, 0.5, (1.80609, 40.9)),
    (-1789.16, 0.0, None),  # 5
    (INF, 0.05, None),  # 6: stop
    (9.896, 1.072, (1.62041, 60.3)),
    (-1.666, 0.123, None),
    (15.968, 1.202, (1.62041, 60.3)),
    (-1.25, 0.5, (1.84665, 23.8)),  # 10
    (-3.197, 0.738, None),
    (INF, 0.81, (1.5168, 64.2)),
    (INF, 0.035, None),
    (INF, 3.7, (1.55919, 53.9)),
    (INF, 0.2, (1.5168, 64.2)),  # 15
    (INF, 0.000916, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US6994668B2/embodiment-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build(0.0)) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
