"""US9798122B2/table-16: zoom lens, 19 elements, 72.1 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d16, d21, d23, d36
    1: (72.1, 2.9, 17.1, 3.48, 26.77, 9.22, 31.86, 47.720753),
    2: (100.0, 2.9, 12.2, 19.67, 21.33, 11.87, 18.45, 47.728579),
    3: (194.0, 2.9, 6.2, 40.33, 4.0, 25.2, 1.8, 47.724487),
}


def rows(d8, d16, d21, d23, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (268.211, 2.1, (1.834, 37.2)),  # 1
        (77.688, 0.2, None),
        (78.47, 9.1, (1.497, 81.6)),
        (300.0, 0.5, None),
        (92.628, 11.7, (1.43875, 95)),  # 5
        (-276.712, 0.2, None),
        (91.695, 7.3, (1.59522, 67.7)),
        (398.949, d8, None),
        (-533.916, 5.1, (1.9165, 31.6)),
        (-61.11, 1.4, (1.816, 46.6)),  # 10
        (61.11, 5.4, None),
        (-109.774, 1.3, (1.59522, 67.7)),
        (46.933, 7.0, (1.80518, 25.4)),
        (-254.3, 2.2, None),
        (-72.191, 1.1, (1.83481, 42.7)),  # 15
        (170.851, d16, None),
        (153.851, 6.5, (1.804, 46.6)),
        (-72.797, 0.2, None),
        (428.584, 7.3, (1.497, 81.6)),
        (-49.133, 1.4, (1.84666, 23.8)),  # 20
        (-119.634, d21, None),
        (-72.589, 1.5, (1.61272, 58.7)),
        (-4319.637, d23, None),
        (INF, 1.2, None),  # 24: stop
        (32.92, 8.2, (1.59522, 67.7)),  # 25
        (-264.639, 0.1, None),
        (35.157, 4.5, (1.43875, 95)),
        (90.333, 2.1, None),
        (-193.592, 1.3, (1.7859, 44.2)),
        (37.027, 17.4, None),  # 30
        (83.055, 6.0, (1.59522, 67.7)),
        (-83.055, 9.0, None),
        (-25.707, 1.3, (1.816, 46.6)),
        (-91.405, 0.2, None),
        (-274.911, 3.6, (1.9165, 31.6)),  # 35
        (-62.715, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798122B2/table-16")
    lens.surfaces.add(index=0, thickness=INF)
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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
