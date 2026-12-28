"""US9690083B2/table-19: zoom lens, 14 elements, 15.45 to 43.3 mm, f/2.9. Optiland 0.7.1.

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
    1: (15.45, 2.9, 17.4, 2.6, 8.25, 7.57, 2.961405),
    2: (26.0, 2.9, 10.2, 10.6, 5.8, 2.02, 2.959231),
    3: (43.3, 2.9, 6.0, 15.36, 1.73, 1.32, 2.964236),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (47.193, 1.2, (1.8081, 22.8)),  # 1
        (30.335, 4.3, (1.497, 81.6)),
        (-443.863, 3.91, None),
        (23.306, 3.9, (1.497, 81.6)),
        (230.761, d5, None),  # 5
        (-55.437, 0.9, (1.816, 46.6)),
        (17.822, 0.7, None),
        (-1676.358, 1.0, (1.7725, 49.6)),
        (8.22, 2.5, (1.84666, 23.8)),
        (94.632, 0.8, None),  # 10
        (-22.977, 0.9, (1.816, 46.6)),
        (83.527, d12, None),
        (INF, 1.0, None),  # 13: stop
        (40.633, 2.9, (1.6968, 55.5)),
        (-9.045, 0.9, (1.85026, 32.3)),  # 15
        (-21.935, d16, None),
        (12.845, 5.5, (1.5924, 68.3)),
        (26.655, 0.1, None),
        (9.6, 3.4, (1.497, 81.6)),
        (159.172, 1.0, (1.8061, 33.3)),  # 20
        (8.174, 0.65, None),
        (14.881, 2.6, (1.83481, 42.7)),
        (-34.835, 2.0, None),
        (-9.404, 1.0, (1.713, 53.9)),
        (-16.184, 7.27, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9690083B2/table-19")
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
