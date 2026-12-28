"""US12181654B2/example-1: zoom lens, 6 elements, 0.569 to 0.551 mm, f/3.12 to 3.11. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, object distance, d4, d6
    1: (0.569, 3.12, 61.0, 20.0, 0.26, 0.595),
    2: (0.551, 3.11, None, 3.15, 0.4395, 0.4155),
}


def rows(d4, d6):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.167, (1.88815, 40.76)),  # 1
        (0.6092, 0.4, None),
        (INF, 0.445, (1.49557, 75)),
        (INF, d4, None),
        (-0.8679, 0.378, (1.51825, 64.14)),  # 5
        (-0.85, d6, None),
        (INF, 0.01, None),  # 7: stop
        (1.9327, 0.958, (1.58482, 40.75)),
        (-3.9801, 0.274, None),
        (1.612, 0.953, (1.49846, 81.54)),  # 10
        (-1.1339, 0.223, (1.97189, 17.47)),
        (-4.3605, 0.802, None),
        (1.2968, 0.7, (1.51825, 64.14)),
        (INF, 0.4, (1.507, 63.26)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US12181654B2/example-1")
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
