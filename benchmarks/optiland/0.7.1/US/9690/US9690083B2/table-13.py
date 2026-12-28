"""US9690083B2/table-13: zoom lens, 14 elements, 15.45 to 44 mm, f/2.9 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.45, 2.9, 17.5, 2.6, 7.3, 6.83, 4.902166),
    2: (26.0, 3.0, 10.2, 9.43, 5.38, 1.92, 4.904255),
    3: (44.0, 3.0, 5.9, 13.89, 1.57, 1.27, 4.899972),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (35.338, 1.2, (1.8081, 22.8)),  # 1
        (24.99, 6.4, (1.497, 81.6)),
        (690.628, 3.85, None),
        (23.872, 3.9, (1.497, 81.6)),
        (262.419, d5, None),  # 5
        (-238.384, 0.9, (1.816, 46.6)),
        (16.865, 0.65, None),
        (-398.851, 1.0, (1.7725, 49.6)),
        (7.67, 2.45, (1.84666, 23.8)),
        (93.036, 0.65, None),  # 10
        (-17.081, 0.9, (1.816, 46.6)),
        (54.165, d12, None),
        (INF, 1.0, None),  # 13: stop
        (53.348, 2.6, (1.6516, 58.5)),
        (-9.54, 0.9, (1.90366, 31.3)),  # 15
        (-18.782, d16, None),
        (11.929, 3.7, (1.603, 65.5)),
        (24.914, 0.25, None),
        (9.037, 3.5, (1.497, 81.6)),
        (69.302, 1.0, (1.8061, 33.3)),  # 20
        (7.737, 0.55, None),
        (13.341, 3.1, (1.83481, 42.7)),
        (-20.699, 1.0, None),
        (-9.383, 1.45, (1.762, 40.1)),
        (-21.077, 7.0, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9690083B2/table-13")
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
