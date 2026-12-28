"""US10996455B2/example-2: zoom lens, 9 elements, 1.015 to 1.184 mm, f/3.73 to 4.04. Optiland
0.7.1.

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
    1: (1.015, 3.725, 79.15, 26.2, 0.5128, 0.1868, 0.3714, 0.6258),
    2: (1.184, 4.042, None, 5.25, 0.1576, 0.542, 0.6516, 0.3456),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.383, (1.88815, 40.76)),  # 1
        (1.3878, 1.099, None),
        (INF, 0.638, (1.49557, 75)),
        (INF, 0.6, None),
        (-6.5257, 1.542, (1.77621, 49.6)),  # 5
        (-2.003, 0.45, (1.59911, 39.24)),
        (-5.8083, d7, None),
        (3.3916, 0.718, (1.59667, 35.31)),
        (-8.4609, d9, None),
        (INF, d10, None),  # 10: stop
        (-7.1747, 0.44, (1.70442, 30.13)),
        (2.3594, 0.473, (1.48915, 70.23)),
        (4.8045, d13, None),
        (4.8345, 0.718, (1.77621, 49.6)),
        (-7.9744, 0.032, None),  # 15
        (5.5772, 1.358, (1.69979, 55.53)),
        (-2.4477, 0.478, (1.93429, 18.9)),
        (-6.2241, 0.964, None),
        (INF, 1.45, (1.51825, 64.14)),
        (INF, 0.56, (1.51825, 64.14)),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10996455B2/example-2")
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
