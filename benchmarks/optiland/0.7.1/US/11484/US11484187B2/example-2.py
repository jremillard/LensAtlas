"""US11484187B2/example-2: zoom lens, 8 elements, 0.95 to 1.26 mm, f/5.31 to 6.26. Optiland 0.7.1.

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
    1: (0.95, 5.31, 52.15, 12.0, 0.26, 0.62),
    2: (1.26, 6.26, 31.1, 3.5, 0.68, 0.2),
}


def rows(d8, d13):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.32, (1.88815, 40.8)),  # 1
        (0.7063, 0.43, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.15, None),
        (-2.4918, 0.51, (1.69979, 55.3)),  # 5
        (-1.2267, 0.09, None),
        (4.2141, 0.73, (1.73234, 54.5)),
        (-2.0953, d8, None),
        (-2.6363, 0.357, (2.01169, 28.1)),
        (-2.5243, 0.02, None),  # 10
        (INF, 0.0, None),  # 11: stop
        (INF, 0.643, (2.01169, 28.3)),
        (1.1524, d13, None),
        (INF, 0.48, (1.88815, 40.8)),
        (-2.2296, 0.08, None),  # 15
        (1.7072, 0.823, (1.59143, 60.9)),
        (-2.6473, 0.3, (1.97189, 17.3)),
        (-12.0134, 1.188, None),
        (INF, 0.4, (1.51825, 64.1)),
        (INF, 0.02, (1.515, 64)),  # 20
        (INF, 0.5, (1.6135, 50.5)),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11484187B2/example-2")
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
