"""US10571651B2/data-1: zoom lens, 12 elements, 51.4 to 50.3 mm, f/2.88 to 4. Optiland 0.7.1.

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
    1: (51.4, 2.88, 33.2, INF, 1.01, 7.61, 55.96),
    2: (50.3, 4.0, 33.2, 94.302, 6.84, 1.78, 81.07),
}


def rows(d6, d10, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (53.017, 2.6, (1.5927, 35.3)),  # 1
        (24.876, 13.45, None),
        (-140.44, 2.2, (1.5927, 35.3)),
        (46.402, 5.97, None),
        (49.736, 9.35, (1.7495, 35.3)),  # 5
        (-124.558, d6, None),
        (71.41, 2.0, (1.65412, 39.7)),
        (28.981, 6.9, None),
        (33.591, 5.0, (1.85478, 24.8)),
        (83.69, d10, None),  # 10
        (79.836, 8.4, (1.497, 81.5)),
        (-25.138, 1.9, (1.8, 29.8)),
        (-37.507, 0.2, None),
        (40.0, 7.2, (1.618, 63.4)),
        (-40.0, 1.3, (1.65412, 39.7)),  # 15
        (30.497, 4.44, None),
        (INF, 6.53, None),  # 17: stop
        (-19.525, 1.2, (1.95375, 32.3)),
        (139.306, 5.5, (1.497, 81.5)),
        (-20.756, 0.4, None),  # 20
        (-477.536, 4.3, (2.001, 29.1)),
        (-43.8, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10571651B2/data-1")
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
