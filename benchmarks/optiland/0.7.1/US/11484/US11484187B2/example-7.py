"""US11484187B2/example-7: zoom lens, 9 elements, 0.96 to 1.05 mm, f/5.64 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d12
    1: (0.96, 5.64, 54.75, 11.5, 0.28, 0.581),
    2: (1.05, 5.9, 41.55, 2.9, 0.551, 0.31),
}


def rows(d7, d12):
    """Surfaces 1 to 23: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.3, (1.77066, 71.8)),  # 1
        (0.6146, 0.602, None),
        (-3.3604, 0.313, (1.9343, 18.7)),
        (INF, 0.5, (1.80811, 46.6)),
        (-1.5548, 0.05, None),  # 5
        (5.7019, 0.7, (1.82017, 46.4)),
        (-2.0235, d7, None),
        (-19.7784, 0.385, (2.01169, 28.1)),
        (INF, 0.0, None),
        (INF, 0.03, None),  # 10: stop
        (INF, 0.473, (2.01169, 28.3)),
        (1.7147, d12, None),
        (INF, 0.5, (1.73234, 54.7)),
        (-2.9114, 0.06, None),
        (1.5213, 0.9, (1.73234, 54.5)),  # 15
        (-1.6229, 0.3, (2.01169, 28.1)),
        (INF, 0.1, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.3, None),
        (INF, 0.6, (1.51825, 64.1)),  # 20
        (INF, 0.02, (1.515, 64)),
        (INF, 0.5, (1.6135, 50.5)),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11484187B2/example-7")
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
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
