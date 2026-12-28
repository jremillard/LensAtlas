"""US9690083B2/table-10: zoom lens, 14 elements, 15.45 to 44.3 mm, f/2.9. Optiland 0.7.1.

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
    1: (15.45, 2.9, 17.6, 2.5, 8.62, 8.69, 5.634305),
    2: (26.0, 2.9, 10.2, 10.38, 7.76, 1.66, 5.635782),
    3: (44.3, 2.9, 5.9, 15.92, 1.37, 2.52, 5.628962),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (33.72, 1.2, (1.8081, 22.8)),  # 1
        (24.725, 5.05, (1.497, 81.6)),
        (179.826, 4.39, None),
        (28.313, 3.65, (1.497, 81.6)),
        (444.801, d5, None),  # 5
        (-98.737, 0.9, (1.816, 46.6)),
        (18.393, 1.0, None),
        (-20.217, 1.0, (1.7725, 49.6)),
        (13.949, 2.45, (1.84666, 23.8)),
        (-39.218, 0.25, None),  # 10
        (-37.21, 0.9, (1.816, 46.6)),
        (181.034, d12, None),
        (INF, 1.0, None),  # 13: stop
        (146.637, 2.65, (1.72916, 54.7)),
        (-11.736, 0.9, (1.90366, 31.3)),  # 15
        (-38.854, d16, None),
        (10.93, 6.15, (1.64, 60.1)),
        (1982.179, 0.55, None),
        (8.701, 3.5, (1.43875, 95)),
        (-14.272, 1.0, (1.79952, 42.2)),  # 20
        (7.865, 0.5, None),
        (13.856, 3.75, (1.816, 46.6)),
        (-23.057, 0.75, None),
        (-8.568, 1.0, (1.72916, 54.7)),
        (-19.384, 5.0, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9690083B2/table-10")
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
