"""US10996455B2/example-5: zoom lens, 9 elements, 1.038 to 1.339 mm, f/3.64 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d9, d10, d12
    1: (1.038, 3.643, 76.4, 28.5, 0.9783, 0.2371, 0.41, 0.6329),
    2: (1.339, 4.002, None, 2.65, 0.1185, 1.0969, 0.6936, 0.3493),
}


def rows(d7, d9, d10, d12):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number) at the e line."""
    return [
        (INF, 0.383, (1.88815, 40.76)),  # 1
        (1.3455, 1.162, None),
        (-5.3608, 0.797, (1.51825, 64.14)),
        (-2.5651, 0.375, None),
        (-2.1661, 0.542, (1.72733, 29.23)),  # 5
        (3.6031, 0.871, (1.77621, 49.6)),
        (-2.6936, d7, None),
        (2.9415, 0.718, (1.59667, 35.31)),
        (-27.8209, d9, None),
        (INF, d10, None),  # 10: stop
        (-2.8799, 0.901, (1.48915, 70.23)),
        (2.9507, d12, None),
        (3.5161, 0.766, (1.77621, 49.6)),
        (-10.2894, 0.031, None),
        (3.4931, 1.447, (1.69979, 55.53)),  # 15
        (-2.0392, 0.478, (1.97189, 17.47)),
        (-13.4569, 0.082, None),
        (INF, 0.45, (1.51825, 64.14)),
        (INF, 0.48, None),
        (INF, 1.0, (1.51825, 64.14)),  # 20
        (INF, 0.55, (1.56606, 60.67)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10996455B2/example-5")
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
