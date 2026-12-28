"""US11150462B2/example-5: zoom lens, 8 elements, 0.999 to 1.034 mm, f/3.04 to 3.15. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, object distance, d8, d10, d18
    1: (0.999, 3.04, 73.4, 26.5, 0.032, 1.162, -0.000681),
    2: (1.034, 3.15, None, 8.7, 0.658, 0.536, -0.000652),
}


def rows(d8, d10, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.378, (1.88815, 40.76)),  # 1
        (1.373, 1.583, None),
        (-2.673, 0.463, (1.51825, 64.14)),
        (9.531, 2.338, (1.88815, 40.76)),
        (-4.189, 0.05, None),  # 5
        (4.059, 0.745, (1.48915, 70.23)),
        (-11.662, 0.285, None),
        (INF, d8, None),  # 8: stop
        (3.272, 0.442, (1.80642, 34.97)),
        (2.339, d10, None),  # 10
        (3.579, 1.382, (1.77621, 49.6)),
        (-2.919, 0.488, (1.97189, 17.47)),
        (-13.679, 0.32, None),
        (INF, 0.4, (1.515, 75)),
        (INF, 0.5, None),  # 15
        (2.725, 1.43, (1.51825, 64.14)),
        (INF, 0.58, (1.51825, 64.14)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11150462B2/example-5")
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
