"""US10996455B2/example-1: zoom lens, 9 elements, 1.038 to 1.249 mm, f/4.2 to 4.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d9, d10, d13
    1: (1.038, 4.2, 80.25, 26.3, 0.4436, 0.1905, 0.4492, 0.6767),
    2: (1.249, 4.728, None, 4.35, 0.1823, 0.4518, 0.7865, 0.3394),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.383, (1.88815, 40.76)),  # 1
        (1.4062, 1.093, None),
        (INF, 0.638, (1.49557, 75)),
        (INF, 0.606, None),
        (-215.6063, 2.049, (1.77621, 49.6)),  # 5
        (-1.7919, 0.447, (1.59911, 39.24)),
        (59.7123, d7, None),
        (2.7313, 0.717, (1.59667, 35.31)),
        (-7.2342, d9, None),
        (INF, d10, None),  # 10: stop
        (-4.1724, 0.441, (1.70442, 30.13)),
        (2.7263, 0.478, (1.48915, 70.23)),
        (4.4792, d13, None),
        (5.7382, 0.638, (1.77621, 49.6)),
        (-7.8439, 0.032, None),  # 15
        (5.5805, 1.289, (1.69979, 55.53)),
        (-2.1954, 0.4785, (1.93429, 18.9)),
        (-4.244, 1.203, None),
        (INF, 1.45, (1.51825, 64.14)),
        (INF, 0.55, (1.88815, 40.76)),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10996455B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
