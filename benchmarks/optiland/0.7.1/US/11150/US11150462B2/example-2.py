"""US11150462B2/example-2: zoom lens, 7 elements, 1.039 to 1.079 mm, f/2.99 to 3.11. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, object distance, d9, d11, d19
    1: (1.039, 2.99, 71.8, 27.3, 0.033, 1.3, -0.003697),
    2: (1.079, 3.11, None, 8.97, 0.766, 0.567, -0.005681),
}


def rows(d9, d11, d19):
    """Surfaces 1 to 19: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.39, (1.88815, 40.76)),  # 1
        (1.373, 1.087, None),
        (INF, 0.624, (1.49557, 75)),
        (INF, 0.46, None),
        (-4.977, 2.941, (1.93429, 18.9)),  # 5
        (-5.193, 0.051, None),
        (6.099, 1.044, (1.48915, 70.23)),
        (-5.065, 0.3, None),
        (INF, d9, None),  # 9: stop
        (3.819, 0.468, (1.73429, 28.46)),  # 10
        (2.708, d11, None),
        (3.53, 1.643, (1.73234, 54.68)),
        (-2.928, 0.5, (1.93429, 18.9)),
        (-22.619, 0.6, None),
        (INF, 0.5, (1.51825, 64.14)),  # 15
        (INF, 0.78, None),
        (2.808, 1.5, (1.51825, 64.14)),
        (INF, 0.55, (1.56606, 60.67)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11150462B2/example-2")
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
