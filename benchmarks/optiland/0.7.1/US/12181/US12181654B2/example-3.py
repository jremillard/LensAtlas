"""US12181654B2/example-3: zoom lens, 6 elements, 0.552 to 0.533 mm, f/4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, object distance, d2, d4
    1: (0.552, 4.07, 63.8, 11.75, 1.013, 0.347),
    2: (0.533, 4.07, None, 3.11, 1.222, 0.138),
}


def rows(d2, d4):
    """Surfaces 1 to 14: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.16, (1.88815, 40.78)),  # 1
        (0.6283, d2, None),
        (-0.9625, 0.356, (1.48915, 70.23)),
        (-0.9532, d4, None),
        (INF, 0.02, None),  # 5: stop
        (2.1367, 0.89, (1.58482, 40.75)),
        (-2.1367, 0.18, None),
        (1.6271, 0.935, (1.49846, 81.54)),
        (-1.0356, 0.223, (1.97189, 17.47)),
        (-4.1943, 0.132, None),  # 10
        (INF, 0.3, (1.523, 65.13)),
        (INF, 0.33, None),
        (1.38, 0.67, (1.51825, 64.14)),
        (INF, 0.3898, (1.507, 63.26)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US12181654B2/example-3")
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
