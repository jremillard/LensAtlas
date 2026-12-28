"""US10898061B2/example-4: zoom lens, 8 elements, 1 to 1.34 mm, f/6.1 to 7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d13, d18
    1: (1.0, 6.1, 67.9, 10.06, 1.161, 1.047, 0.019237),
    2: (1.34, 7.4, 41.1, 1.89, 0.12, 2.088, 0.019539),
}


def rows(d6, d13, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.356, (1.883, 40.8)),  # 1
        (1.3, 0.6, None),
        (-1.311, 0.552, (1.84666, 23.8)),
        (-1.597, 0.089, None),
        (1.315, 0.379, (1.7725, 49.6)),  # 5
        (1.585, d6, None),
        (INF, 0.082, None),  # 7: stop
        (2.67, 0.267, (1.883, 40.8)),
        (1.871, 0.623, (1.84666, 23.8)),
        (2.907, 0.096, None),  # 10
        (-12.488, 0.267, (1.84666, 23.8)),
        (1.288, 0.531, (1.7725, 49.6)),
        (-1.322, d13, None),
        (4.647, 0.445, (1.72916, 54.7)),
        (14.634, 0.429, None),  # 15
        (INF, 1.0, (1.51407, 73.4)),
        (INF, 0.2, (1.51, 63)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10898061B2/example-4")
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
