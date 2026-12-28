"""US9645367B2/table-10: zoom lens, 18 elements, 153.7 to 485.4 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d8, d16, d25, d32
    1: (153.7, 4.6, 7.9, 36.234, 43.068, 31.94, 23.059, 49.434084),
    2: (274.98, 5.1, 4.4, 104.733, 21.232, 25.687, 15.269, 63.482452),
    3: (485.4, 5.7, 2.5, 156.731, 3.5, 13.033, 1.9, 89.505197),
}


def rows(d5, d8, d16, d25, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (276.89, 3.0, (1.8061, 40.9)),  # 1
        (127.962, 9.494, (1.497, 81.6)),
        (1476.19, 0.1, None),
        (172.079, 9.121, (1.497, 81.6)),
        (-922.48, d5, None),  # 5
        (130.719, 5.509, (1.71736, 29.5)),
        (-271.448, 3.169, (1.7432, 49.3)),
        (58.102, d8, None),
        (84.414, 3.935, (1.497, 81.6)),
        (-427.703, 1.694, None),  # 10
        (-76.955, 1.45, (1.8061, 40.9)),
        (427.083, 1.75, None),
        (55.509, 6.172, (1.62004, 36.3)),
        (-95.12, 1.45, (1.72916, 54.7)),
        (121.155, 4.7, None),  # 15
        (INF, d16, None),  # 16: stop
        (677.151, 1.55, (1.71736, 29.5)),
        (80.575, 0.7, None),
        (117.012, 6.286, (1.58313, 59.4)),
        (-82.863, 0.3, None),  # 20
        (119.646, 8.136, (1.58913, 61.2)),
        (-40.943, 1.4, (1.7495, 35.3)),
        (-706.21, 0.1, None),
        (70.564, 4.98, (1.65844, 50.9)),
        (-247.208, d25, None),  # 25
        (140.606, 1.3, (1.83481, 42.7)),
        (42.727, 3.457, None),
        (-2015.067, 4.946, (1.71736, 29.5)),
        (-39.267, 1.3, (1.497, 81.6)),
        (2519.443, 20.053, None),  # 30
        (-48.532, 1.2, (1.804, 46.6)),
        (-153.423, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9645367B2/table-10")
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
