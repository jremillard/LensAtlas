"""US11484187B2/example-3: zoom lens, 8 elements, 0.98 to 1.06 mm, f/5.74 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, object distance, d8, d13
    1: (0.98, 5.74, 54.15, 12.0, 0.26, 0.63),
    2: (1.06, 5.97, 40.5, 2.85, 0.54, 0.34),
}


def rows(d8, d13):
    """Surfaces 1 to 22: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.3, (1.77066, 71.8)),  # 1
        (0.703, 0.48, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.11, None),
        (-2.461, 0.52, (1.51825, 63.9)),  # 5
        (-1.485, 0.08, None),
        (2.92, 0.77, (1.75844, 52.1)),
        (-1.961, d8, None),
        (-1.8, 0.402, (1.85504, 23.6)),
        (-1.9191, 0.02, None),  # 10
        (INF, 0.0, None),  # 11: stop
        (5.0, 0.628, (1.97189, 17.3)),
        (1.1897, d13, None),
        (2.703, 0.48, (1.88815, 40.5)),
        (INF, 0.08, None),  # 15
        (1.717, 0.93, (1.73234, 54.5)),
        (-1.717, 0.3, (2.01169, 28.1)),
        (INF, 0.45, None),
        (INF, 0.4, (1.51825, 64.1)),
        (INF, 0.02, (1.515, 64)),  # 20
        (INF, 0.5, (1.6135, 50.5)),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11484187B2/example-3")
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
