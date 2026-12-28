"""US11150462B2/example-4: zoom lens, 8 elements, 1 to 1.025 mm, f/3.81 to 3.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d10, d12, d17
    1: (1.0, 3.81, 67.3, 27.5, 0.034, 1.012, 0.000182),
    2: (1.025, 3.94, None, 9.1, 0.497, 0.56, -0.000309),
}


def rows(d10, d12, d17):
    """Surfaces 1 to 17: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.395, (1.88815, 40.76)),  # 1
        (1.408, 0.85, None),
        (INF, 0.635, (1.49557, 75)),
        (INF, 0.3, None),
        (-4.017, 0.492, (1.51825, 64.14)),  # 5
        (-21.659, 2.784, (1.88815, 40.76)),
        (-3.554, 0.052, None),
        (2.623, 0.779, (1.48915, 70.23)),
        (6.603, 0.299, None),
        (INF, d10, None),  # 10: stop
        (3.03, 0.475, (1.85504, 23.78)),
        (2.132, d12, None),
        (3.312, 1.448, (1.77621, 49.6)),
        (-2.363, 0.501, (1.93429, 18.9)),
        (-18.495, 0.638, None),  # 15
        (2.855, 2.08, (1.51825, 64.14)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11150462B2/example-4")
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
