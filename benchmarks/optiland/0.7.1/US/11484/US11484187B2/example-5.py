"""US11484187B2/example-5: zoom lens, 9 elements, 0.98 to 1.14 mm, f/5.33 to 5.82. Optiland 0.7.1.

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
    1: (0.98, 5.33, 53.65, 11.5, 0.25, 0.549),
    2: (1.14, 5.82, 36.9, 3.25, 0.527, 0.272),
}


def rows(d7, d12):
    """Surfaces 1 to 23: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.3, (1.77066, 71.8)),  # 1
        (0.5874, 0.552, None),
        (-0.8605, 0.393, (2.01169, 28.1)),
        (-1.0217, 0.06, None),
        (2.0638, 0.7, (1.82017, 46.4)),  # 5
        (-0.92, 0.3, (1.85504, 23.6)),
        (-1.8345, d7, None),
        (-3.3916, 0.459, (1.88815, 40.5)),
        (INF, 0.0, None),
        (INF, 0.03, None),  # 10: stop
        (13.6515, 0.599, (2.01169, 28.1)),
        (1.6354, d12, None),
        (2.5409, 0.675, (1.88815, 40.5)),
        (-7.4142, 0.1, None),
        (1.8079, 0.93, (1.69979, 55.3)),  # 15
        (-1.286, 0.3, (2.01169, 28.1)),
        (-13.7738, 0.1, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.283, None),
        (INF, 0.6, (1.51825, 64.1)),  # 20
        (INF, 0.02, (1.515, 64)),
        (INF, 0.5, (1.6135, 50.5)),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11484187B2/example-5")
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
