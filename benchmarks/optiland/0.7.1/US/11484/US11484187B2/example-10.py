"""US11484187B2/example-10: zoom lens, 7 elements, 0.96 to 1.03 mm, f/5.65 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, object distance, d8, d11
    1: (0.96, 5.65, 56.15, 12.5, 0.17, 0.6),
    2: (1.03, 5.87, 43.0, 2.85, 0.44, 0.33),
}


def rows(d8, d11):
    """Surfaces 1 to 20: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.2, (1.77066, 71.8)),  # 1
        (0.703, 0.54, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.08, None),
        (-4.995, 0.56, (1.75844, 52.3)),  # 5
        (-2.256, 0.08, None),
        (2.593, 0.77, (1.75844, 52.3)),
        (-2.107, d8, None),
        (INF, 0.03, None),  # 9: stop
        (INF, 0.68, (1.85504, 23.8)),  # 10
        (1.381, d11, None),
        (2.593, 0.48, (1.88815, 40.8)),
        (INF, 0.08, None),
        (1.581, 0.9, (1.69979, 55.5)),
        (-1.581, 0.3, (2.01169, 28.3)),  # 15
        (INF, 0.38, None),
        (INF, 0.4, (1.51825, 64.1)),
        (INF, 0.02, (1.515, 64)),
        (INF, 0.5, (1.6135, 50.5)),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11484187B2/example-10")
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
