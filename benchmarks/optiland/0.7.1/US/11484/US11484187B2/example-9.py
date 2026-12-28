"""US11484187B2/example-9: zoom lens, 9 elements, 0.99 to 1.08 mm, f/5.48 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, object distance, d8, d14
    1: (0.99, 5.48, 55.25, 12.0, 0.26, 0.62),
    2: (1.08, 5.67, 40.2, 2.85, 0.602, 0.278),
}


def rows(d8, d14):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.3, (1.77066, 71.8)),  # 1
        (0.7129, 0.518, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.11, None),
        (-2.2813, 0.52, (1.51825, 63.9)),  # 5
        (-1.5684, 0.08, None),
        (2.1863, 0.719, (1.69979, 55.3)),
        (-2.1826, d8, None),
        (-7.1754, 0.31, (1.88815, 40.5)),
        (-9.7269, 0.03, None),  # 10
        (INF, 0.0, None),  # 11: stop
        (11.6454, 0.4, (1.77621, 49.4)),
        (-4.0836, 0.325, (2.01169, 28.1)),
        (1.8826, d14, None),
        (5.7087, 0.48, (1.88815, 40.5)),  # 15
        (-6.6163, 0.08, None),
        (1.5481, 0.93, (1.73234, 54.5)),
        (-2.0839, 0.3, (2.01169, 28.1)),
        (13.7216, 0.45, None),
        (INF, 0.4, (1.51825, 64.1)),  # 20
        (INF, 0.02, (1.515, 64)),
        (INF, 0.5, (1.6135, 50.5)),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11484187B2/example-9")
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
