"""US10898061B2/example-5: zoom lens, 8 elements, 1.37 to 1.75 mm, f/5.8 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, object distance, d5, d13, d18
    1: (1.37, 5.8, 74.4, 9.01, 1.583, 0.33, 0.040174),
    2: (1.75, 7.1, 43.8, 2.2, 0.115, 1.798, 0.039765),
}


def rows(d5, d13, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.44, (1.883, 40.8)),  # 1
        (3.125, 0.592, None),
        (-2.063, 1.476, (1.883, 40.8)),
        (-3.4, 0.33, (1.7725, 49.6)),
        (-2.596, d5, None),  # 5
        (INF, 0.088, None),  # 6: stop
        (1.497, 0.66, (1.883, 40.8)),
        (1.42, 0.411, None),
        (-3.05, 0.415, (1.804, 46.6)),
        (-1.74, 0.296, None),  # 10
        (-9.171, 0.554, (1.7725, 49.6)),
        (-1.659, 0.33, (1.95906, 17.5)),
        (-3.495, d13, None),
        (2.549, 0.496, (1.72916, 54.7)),
        (3.822, 1.149, None),  # 15
        (INF, 0.7, (1.51407, 73.4)),
        (INF, 0.25, (1.51, 63)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10898061B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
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
