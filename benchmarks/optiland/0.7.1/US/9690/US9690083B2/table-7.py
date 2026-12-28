"""US9690083B2/table-7: zoom lens, 14 elements, 15.45 to 43.7 mm, f/2.9 to 3. Optiland 0.7.1.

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
    1: (15.45, 2.9, 17.5, 2.6, 9.21, 8.85, 2.584094),
    2: (26.0, 3.0, 10.2, 11.94, 6.48, 2.25, 2.580148),
    3: (43.7, 3.0, 6.0, 17.78, 1.64, 1.25, 2.582103),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (66.033, 1.2, (1.8081, 22.8)),  # 1
        (37.629, 5.3, (1.497, 81.6)),
        (-206.928, 4.45, None),
        (23.718, 3.9, (1.497, 81.6)),
        (128.916, d5, None),  # 5
        (-72.179, 0.9, (1.816, 46.6)),
        (26.493, 0.5, None),
        (-77.883, 1.0, (1.7725, 49.6)),
        (9.781, 2.45, (1.84666, 23.8)),
        (568.348, 0.45, None),  # 10
        (-31.22, 0.9, (1.816, 46.6)),
        (43.32, d12, None),
        (INF, 1.0, None),  # 13: stop
        (39.879, 2.6, (1.6968, 55.5)),
        (-9.873, 0.9, (1.85026, 32.3)),  # 15
        (-27.913, d16, None),
        (10.168, 6.55, (1.62041, 60.3)),
        (46.935, 0.75, None),
        (12.674, 3.5, (1.497, 81.6)),
        (-11.279, 1.0, (1.834, 37.2)),  # 20
        (8.211, 0.25, None),
        (10.03, 2.95, (1.83481, 42.7)),
        (-19.1, 1.1, None),
        (-8.053, 1.0, (1.7725, 49.6)),
        (-31.46, 5.08, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9690083B2/table-7")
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
