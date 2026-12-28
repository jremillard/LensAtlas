"""US11484187B2/example-4: zoom lens, 9 elements, 1.03 to 1.16 mm, f/5.39 to 5.82. Optiland 0.7.1.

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
    1: (1.03, 5.39, 45.4, 11.5, 0.23, 0.547),
    2: (1.16, 5.82, 33.15, 3.25, 0.52, 0.257),
}


def rows(d7, d12):
    """Surfaces 1 to 23: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.3, (1.77066, 71.8)),  # 1
        (0.8299, 0.473, None),
        (-3.5356, 0.3, (2.01169, 28.1)),
        (1.3737, 0.7, (1.75844, 52.1)),
        (-1.8531, 0.06, None),  # 5
        (2.312, 0.75, (1.88815, 40.5)),
        (-2.6375, d7, None),
        (-4.9521, 0.498, (2.01169, 28.1)),
        (INF, 0.0, None),
        (INF, 0.03, None),  # 10: stop
        (INF, 0.4, (2.01169, 28.3)),
        (1.8571, d12, None),
        (2.4588, 0.633, (1.88815, 40.5)),
        (-4.6447, 0.06, None),
        (1.7303, 0.745, (1.69979, 55.3)),  # 15
        (-1.2308, 0.3, (2.01169, 28.1)),
        (8.1714, 0.1, None),
        (INF, 0.3, (1.523, 65.1)),
        (INF, 0.197, None),
        (INF, 0.6, (1.51825, 64.1)),  # 20
        (INF, 0.02, (1.515, 64)),
        (INF, 0.5, (1.6135, 50.5)),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11484187B2/example-4")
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
