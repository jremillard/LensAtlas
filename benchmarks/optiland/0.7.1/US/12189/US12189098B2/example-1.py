"""US12189098B2/example-1: zoom lens, 12 elements, 49.29 to 147.49 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d20, d22
    1: (49.29, 4.12, 12.4, 1.99, 34.58, 16.1, 25.2),
    2: (88.26, 4.12, 6.82, 19.31, 17.26, 10.27, 31.03),
    3: (147.49, 4.12, 4.05, 33.49, 3.08, 24.03, 17.27),
}


def rows(d6, d11, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (143.242, 4.0, (1.497, 81.6)),  # 1
        (-143.242, 0.2, None),
        (43.357, 4.5, (1.497, 81.6)),
        (202.735, 10.42, None),
        (572.578, 1.2, (1.76182, 26.5)),  # 5
        (79.39, d6, None),
        (62.416, 0.8, (1.5168, 64.2)),
        (26.127, 2.25, None),
        (-37.802, 0.7, (1.83481, 42.7)),
        (37.23, 1.5, (1.94594, 18)),  # 10
        (224.375, d11, None),
        (INF, 0.75, None),  # 12: stop
        (43.472, 3.3, (1.6968, 55.5)),
        (-58.067, 0.2, None),
        (21.339, 5.8, (1.62041, 60.3)),  # 15
        (-43.365, 0.8, (1.92286, 18.9)),
        (47.508, 3.75, None),
        (30.401, 4.7, (1.92286, 18.9)),
        (-22.57, 0.7, (1.90366, 31.3)),
        (14.836, d20, None),  # 20
        (33.444, 2.7, (1.48749, 70.2)),
        (INF, d22, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12189098B2/example-1")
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
    # From surface 22, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
