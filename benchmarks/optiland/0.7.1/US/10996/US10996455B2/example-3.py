"""US10996455B2/example-3: zoom lens, 10 elements, 1.049 to 1.334 mm, f/3.62 to 3.96. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d9, d10, d13
    1: (1.049, 3.615, 80.1, 26.35, 0.9606, 0.1884, 0.3962, 0.6377),
    2: (1.334, 3.956, None, 2.55, 0.0697, 1.0793, 0.7026, 0.3313),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 0.383, (1.88815, 40.76)),  # 1
        (1.317, 1.176, None),
        (-7.4132, 0.797, (1.51825, 64.14)),
        (-2.3089, 0.374, None),
        (-1.9522, 0.542, (1.72733, 29.23)),  # 5
        (11.8496, 0.723, (1.77621, 49.6)),
        (-2.5443, d7, None),
        (2.981, 0.718, (1.59667, 35.31)),
        (-24.2805, d9, None),
        (INF, d10, None),  # 10: stop
        (-5.8402, 0.44, (1.70442, 30.13)),
        (25.1198, 0.4585, (1.48915, 70.23)),
        (2.9224, d13, None),
        (3.8937, 0.766, (1.77621, 49.6)),
        (-17.1962, 0.032, None),  # 15
        (2.6593, 1.358, (1.69979, 55.53)),
        (-2.7452, 0.4785, (1.97189, 17.47)),
        (88.9617, 0.382, None),
        (INF, 0.45, (1.51825, 64.14)),
        (INF, 0.6586, None),  # 20
        (INF, 0.55, (1.56606, 60.67)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10996455B2/example-3")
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
