"""US11249290B2/data-2: zoom lens, 11 elements, 13.93 to 48.5 mm, f/5.6 to 6.3. Optiland 0.7.1.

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
    1: (13.93, 5.6, 12.15, 0.79, 11.2, 9.5, 2.4),
    2: (48.5, 6.3, 3.54, 11.23, 0.75, 3.0, 8.9),
}


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (18.951, 1.29, (1.60311, 60.6)),  # 1
        (536.562, 0.15, None),
        (11.186, 0.45, (1.85478, 24.8)),
        (8.281, 1.34, (1.48749, 70.2)),
        (16.788, d5, None),  # 5
        (36.096, 0.4, (1.83481, 42.7)),
        (13.545, 0.79, None),
        (-12.399, 0.4, (1.83481, 42.7)),
        (14.872, 1.04, (1.95906, 17.5)),
        (309.176, d10, None),  # 10
        (INF, 0.2, None),  # 11: stop
        (13.225, 1.99, (1.48749, 70.2)),
        (-5.018, 0.4, (1.91082, 35.3)),
        (-10.057, 0.23, None),
        (85.124, 1.14, (1.48749, 70.2)),  # 15
        (-10.61, d16, None),
        (-49.493, 1.18, (1.62588, 35.7)),
        (-7.924, 1.43, None),
        (-5.636, 0.4, (1.7725, 49.6)),
        (58.472, d20, None),  # 20
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11249290B2/data-2")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
