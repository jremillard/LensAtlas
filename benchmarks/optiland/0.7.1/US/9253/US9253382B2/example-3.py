"""US9253382B2/example-3: zoom lens, 15 elements, 56.8 to 241.32 mm, f/4.16 to 5.88. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26, d28
    1: (56.8, 4.16, 13.52, 5.87, 24.92, 19.96, 4.1, 11.86, 38.57),
    2: (135.16, 5.18, 5.77, 43.27, 11.82, 13.68, 3.4, 12.56, 57.95),
    3: (241.32, 5.88, 3.24, 60.87, 1.5, 16.56, 2.05, 13.91, 65.38),
}


def rows(d5, d10, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (70.708, 4.54, (1.48749, 70.2)),  # 1
        (INF, 0.15, None),
        (96.801, 1.7, (1.65412, 39.7)),
        (38.081, 6.35, (1.48749, 70.2)),
        (328.523, d5, None),  # 5
        (-184.565, 0.8, (1.713, 53.9)),
        (19.233, 2.61, (1.80809, 22.8)),
        (43.17, 2.06, None),
        (-40.963, 0.8, (1.804, 46.6)),
        (66857.597, d10, None),  # 10
        (156.448, 2.88, (1.804, 46.6)),
        (-53.274, 2.84, None),
        (30.717, 5.21, (1.497, 81.5)),
        (-48.144, 1.12, (1.90366, 31.3)),
        (127.403, 2.65, None),  # 15
        (INF, d16, None),  # 16: stop
        (-85.617, 1.0, (1.8061, 33.3)),
        (39.709, 0.36, None),
        (57.007, 3.21, (1.72916, 54.7)),
        (-41.442, 0.1, None),  # 20
        (28.396, 3.21, (1.65844, 50.9)),
        (267.012, d22, None),
        (-115.808, 1.56, (1.76182, 26.5)),
        (-39.33, 2.16, None),
        (-39.123, 0.7, (1.6968, 55.5)),  # 25
        (28.866, d26, None),
        (46.017, 2.6, (1.54072, 47.2)),
        (131.738, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9253382B2/example-3")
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
