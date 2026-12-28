"""US11150462B2/example-3: zoom lens, 8 elements, 1.014 to 1.038 mm, f/2.95 to 3.04. Optiland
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

POSITIONS = {  # focal length, F-number, half field, object distance, d10, d12, d18
    1: (1.014, 2.95, 72.5, 27.3, 0.033, 1.158, 0.007653),
    2: (1.038, 3.04, None, 8.95, 0.614, 0.577, 0.007646),
}


def rows(d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.374, (1.88815, 40.76)),  # 1
        (1.415, 0.872, None),
        (INF, 0.624, (1.49557, 75)),
        (INF, 0.418, None),
        (-3.206, 0.484, (1.51825, 64.14)),  # 5
        (INF, 2.462, (1.88815, 40.76)),
        (-3.748, 0.052, None),
        (3.608, 0.796, (1.48915, 70.23)),
        (INF, 0.296, None),
        (INF, d10, None),  # 10: stop
        (3.292, 0.468, (1.80642, 34.97)),
        (2.384, d12, None),
        (4.293, 1.42, (1.77621, 49.6)),
        (-1.744, 0.499, (1.93429, 18.9)),
        (-4.691, 0.936, None),  # 15
        (8.017, 1.4, (1.51825, 64.14)),
        (INF, 0.56, (1.51825, 64.14)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11150462B2/example-3")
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
