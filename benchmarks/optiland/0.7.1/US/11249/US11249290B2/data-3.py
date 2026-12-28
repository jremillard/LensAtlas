"""US11249290B2/data-3: zoom lens, 12 elements, 13.93 to 69 mm, f/5.6 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d20
    1: (13.93, 5.6, 12.15, 1.12, 13.65, 9.5, 1.81),
    2: (69.0, 6.6, 2.49, 14.02, 0.75, 3.0, 8.31),
}


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (22.696, 1.48, (1.60311, 60.6)),  # 1
        (-582.068, 0.15, None),
        (12.233, 0.45, (1.85478, 24.8)),
        (9.27, 1.71, (1.497, 81.5)),
        (19.153, d5, None),  # 5
        (343.667, 0.4, (1.83481, 42.7)),
        (20.802, 0.62, None),
        (-17.856, 0.4, (1.83481, 42.7)),
        (9.575, 1.09, (1.95906, 17.5)),
        (29.084, d10, None),  # 10
        (INF, 0.2, None),  # 11: stop
        (28.013, 2.2, (1.48749, 70.2)),
        (-4.516, 0.4, (1.91082, 35.3)),
        (-8.505, 1.38, None),
        (40.584, 1.36, (1.48749, 70.2)),  # 15
        (-9.242, d16, None),
        (-12.013, 1.01, (1.72825, 28.5)),
        (-6.23, 1.28, None),
        (-4.709, 0.4, (1.7725, 49.6)),
        (44.234, d20, None),  # 20
        (-101.818, 1.09, (1.48749, 70.2)),
        (-11.566, 1.0, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11249290B2/data-3")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
