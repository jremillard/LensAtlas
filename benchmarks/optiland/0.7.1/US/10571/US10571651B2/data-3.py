"""US10571651B2/data-3: zoom lens, 11 elements, 51.65 to 49.59 mm, f/2.88 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d10, d21
    1: (51.65, 2.88, 33.07, INF, 0.94, 7.61, 57.68),
    2: (49.59, 4.0, 33.07, 64.676, 6.9, 1.65, 91.79),
}


def rows(d6, d10, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (57.913, 1.8, (1.57501, 41.5)),  # 1
        (22.917, 12.6, None),
        (-213.186, 1.4, (1.60342, 38)),
        (42.834, 1.14, None),
        (34.281, 8.5, (1.66998, 39.3)),  # 5
        (-198.193, d6, None),
        (98.2, 1.4, (1.6779, 55.3)),
        (28.251, 7.32, None),
        (36.514, 4.2, (1.95375, 32.3)),
        (161.103, d10, None),  # 10
        (71.427, 8.2, (1.497, 81.5)),
        (-24.115, 1.8, (1.78472, 25.7)),
        (-37.517, 9.59, None),
        (INF, 1.99, None),  # 14: stop
        (34.015, 2.9, (1.7495, 35.3)),  # 15
        (26.603, 4.87, None),
        (-18.44, 1.0, (1.95375, 32.3)),
        (101.982, 6.5, (1.497, 81.5)),
        (-21.254, 0.15, None),
        (2345.521, 6.1, (1.91082, 35.3)),  # 20
        (-39.109, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10571651B2/data-3")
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
