"""US9784950B2/table-13: zoom lens, 14 elements, 15.29 to 43.2 mm, f/2.9. Optiland 0.7.1.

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
    1: (15.29, 2.9, 17.9, 2.5, 12.56, 6.4, 5.502365),
    2: (26.0, 2.9, 10.4, 11.73, 8.72, 1.0, 5.507931),
    3: (43.2, 2.9, 6.1, 17.4, 1.6, 2.46, 5.502466),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (65.158, 1.2, (1.8081, 22.8)),  # 1
        (38.658, 3.7, (1.497, 81.6)),
        (-222.787, 4.41, None),
        (22.703, 3.3, (1.48749, 70.2)),
        (111.448, d5, None),  # 5
        (-51.534, 0.9, (1.755, 52.3)),
        (10.958, 1.4, None),
        (-18.976, 1.0, (1.72916, 54.7)),
        (-43.739, 0.1, None),
        (16.919, 2.0, (1.84666, 23.8)),  # 10
        (500.0, 0.9, (1.72916, 54.7)),
        (26.515, d12, None),
        (INF, 1.0, None),  # 13: stop
        (62.812, 2.4, (1.60311, 60.7)),
        (-11.557, 0.9, (1.85026, 32.3)),  # 15
        (-26.419, d16, None),
        (10.989, 2.1, (1.618, 63.4)),
        (413.942, 0.1, None),
        (12.126, 2.98, (1.43875, 95)),
        (-39.367, 1.0, (1.7432, 49.3)),  # 20
        (10.186, 3.08, None),
        (20.988, 4.09, (1.804, 46.6)),
        (-27.625, 1.41, None),
        (-8.539, 0.95, (1.8, 29.9)),
        (-22.601, 5.0, None),  # 25
        (INF, 1.2, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9784950B2/table-13")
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
