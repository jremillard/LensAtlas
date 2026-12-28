"""US10898061B2/example-2: zoom lens, 8 elements, 1 to 1.39 mm, f/8.1 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d14, d19
    1: (1.0, 8.1, 70.1, 10.02, 1.221, 0.929, -0.000006),
    2: (1.39, 10.0, 40.0, 1.87, 0.07, 2.08, -0.000321),
}


def rows(d6, d14, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.35, (1.883, 40.8)),  # 1
        (1.372, 0.619, None),
        (-1.251, 0.613, (1.80611, 40.7)),
        (-1.565, 0.044, None),
        (1.328, 0.321, (1.7495, 35.3)),  # 5
        (1.571, d6, None),
        (INF, 0.07, None),  # 7: stop
        (2.643, 0.263, (1.95906, 17.5)),
        (2.469, 0.044, None),
        (1.22, 0.404, (1.883, 40.8)),  # 10
        (1.202, 0.302, None),
        (24.692, 0.263, (1.84666, 23.8)),
        (1.338, 0.547, (1.7725, 49.6)),
        (-1.535, d14, None),
        (3.81, 0.35, (1.72916, 54.7)),  # 15
        (9.976, 0.47, None),
        (INF, 0.876, (1.51407, 73.4)),
        (INF, 0.263, (1.51, 63)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10898061B2/example-2")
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
