"""US8614854B2/example-4: zoom lens, 19 elements, 72.2 to 289.98 mm, f/4.05 to 5.89. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d19, d26, d32, d34
    1: (72.2, 4.05, 16.68, 11.03, 26.31, 4.67, 16.24, 13.7, 2.12, 39.172717),
    2: (135.0, 4.25, 9.1, 41.03, 15.63, 21.45, 10.14, 10.88, 4.97, 39.176591),
    3: (289.98, 5.89, 4.27, 65.03, 1.28, 44.06, 1.88, 1.0, 14.84, 39.142261),
}


def rows(d5, d10, d16, d19, d26, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (116.158, 5.57, (1.48749, 70.2)),  # 1
        (-1084.393, 0.15, None),
        (90.705, 2.4, (1.6134, 44.3)),
        (53.198, 5.71, (1.43875, 94.9)),
        (265.645, d5, None),  # 5
        (306.636, 2.97, (1.84666, 23.8)),
        (-57.64, 1.2, (1.804, 46.6)),
        (67.05, 2.35, None),
        (-71.849, 1.2, (1.83481, 42.7)),
        (174.072, d10, None),  # 10
        (157.78, 1.2, (1.84666, 23.8)),
        (52.668, 3.88, (1.60311, 60.6)),
        (-81.344, 0.15, None),
        (48.254, 4.28, (1.497, 81.5)),
        (-297.221, 1.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-38.358, 1.2, (1.63854, 55.4)),
        (40.466, 3.03, (1.84666, 23.8)),
        (280.105, d19, None),
        (-133.734, 3.03, (1.6968, 55.5)),  # 20
        (-35.225, 0.15, None),
        (199.391, 4.2, (1.48749, 70.2)),
        (-28.129, 1.0, (1.84666, 23.8)),
        (-81.84, 0.15, None),
        (58.012, 2.52, (1.6968, 55.5)),  # 25
        (1167.596, d26, None),
        (-169.221, 1.1, (1.834, 37.2)),
        (52.668, 2.41, None),
        (97.909, 4.83, (1.80518, 25.4)),
        (-40.123, 4.41, None),  # 30
        (-32.997, 1.1, (1.804, 46.6)),
        (59.999, d32, None),
        (40.936, 3.66, (1.48749, 70.2)),
        (116.651, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8614854B2/example-4")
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
