"""US10310241B2/table-1: zoom lens, 14 elements, 56.5 to 291.188 mm, f/4.6 to 6.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d26
    1: (56.5, 4.6, 14.5, 2.392, 39.049, 3.01, 52.476313),
    2: (132.085, 5.14, 6.0, 53.371, 18.199, 5.736, 57.973426),
    3: (291.188, 6.48, 2.7, 79.101, 3.044, 3.31, 81.827997),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (66.223, 5.94, (1.51633, 64.14)),  # 1
        (990.033, 0.15, None),
        (119.74, 1.7, (1.7859, 44.2)),
        (41.913, 8.27, (1.48749, 70.24)),
        (533.575, d5, None),  # 5
        (-200.863, 1.2, (1.79952, 42.22)),
        (20.538, 2.96, (1.84666, 23.78)),
        (77.368, 2.101, None),
        (-49.938, 1.1, (1.804, 46.58)),
        (3743.504, d10, None),  # 10
        (74.271, 3.22, (1.72916, 54.68)),
        (-101.46, 0.2, None),
        (33.328, 4.92, (1.497, 81.55)),
        (-58.601, 1.2, (1.8061, 33.27)),
        (97.682, 2.7, None),  # 15
        (INF, 15.026, None),  # 16: stop
        (78.451, 1.1, (1.8061, 33.27)),
        (30.401, 1.242, None),
        (67.476, 4.54, (1.58913, 61.13)),
        (-67.476, 0.2, None),  # 20
        (26.356, 3.73, (1.58313, 59.37)),
        (200.093, d22, None),
        (-225.082, 2.11, (1.78472, 25.68)),
        (-47.838, 1.968, None),
        (-44.791, 1.0, (1.6968, 55.53)),  # 25
        (29.861, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-1")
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
