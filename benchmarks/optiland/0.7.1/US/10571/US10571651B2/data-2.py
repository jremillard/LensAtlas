"""US10571651B2/data-2: zoom lens, 12 elements, 51.25 to 49.32 mm, f/2.88 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d10, d22
    1: (51.25, 2.88, 32.49, INF, 1.0, 7.61, 56.02),
    2: (49.32, 4.7, 32.49, 63.353, 7.61, 1.0, 90.55),
}


def rows(d6, d10, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (60.59, 2.3, (1.5927, 35.3)),  # 1
        (25.173, 13.07, None),
        (-101.429, 2.2, (1.5927, 35.3)),
        (44.727, 2.99, None),
        (46.27, 13.0, (1.7495, 35.3)),  # 5
        (-100.0, d6, None),
        (75.985, 1.8, (1.65412, 39.7)),
        (29.614, 8.35, None),
        (35.079, 4.9, (1.80518, 25.4)),
        (139.342, d10, None),  # 10
        (50.228, 8.9, (1.497, 81.5)),
        (-26.687, 1.9, (1.85478, 24.8)),
        (-40.548, 0.2, None),
        (27.561, 5.0, (1.48749, 70.2)),
        (74.852, 1.3, (1.7495, 35.3)),  # 15
        (22.455, 8.18, None),
        (INF, 3.81, None),  # 17: stop
        (-17.787, 1.1, (1.95375, 32.3)),
        (149.117, 5.6, (1.497, 81.5)),
        (-20.853, 0.2, None),  # 20
        (-738.166, 4.3, (1.95375, 32.3)),
        (-37.145, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10571651B2/data-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0))
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
