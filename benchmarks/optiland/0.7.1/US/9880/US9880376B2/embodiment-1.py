"""US9880376B2/embodiment-1: zoom lens, 14 elements, 9.17 to 88.38 mm, f/2.88 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d25
    1: (9.17, 2.88, 41.5, 0.65, 20.0, 4.57, 3.43),
    2: (35.39, 4.95, None, 18.71, 5.24, 11.69, 13.41),
    3: (88.38, 5.77, None, 33.11, 0.32, 11.79, 19.73),
}

ASPHERES = {  # surface: K, A4
    13: (-0.38087, -1.93618e-05),
    14: (3798.65, 7.61748e-06),
    20: (-4.6398, 3.70395e-05),
}  # fmt: skip


def rows(d5, d12, d23, d25):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (60.515, 1.4, (1.90366, 31.3)),  # 1
        (33.62, 4.81, (1.59522, 67.7)),
        (213.334, 0.17, None),
        (39.55, 3.95, (1.59522, 67.7)),
        (344.053, d5, None),  # 5
        (428.645, 0.8, (1.883, 40.8)),
        (9.873, 4.7, None),
        (-27.499, 0.7, (1.62299, 58.2)),
        (37.697, 0.39, None),
        (19.346, 2.11, (1.95906, 17.5)),  # 10
        (91.549, 0.65, (1.83481, 42.7)),
        (42.465, d12, None),
        (9.58, 2.37, (1.6935, 53.2)),
        (493.816, 1.49, None),
        (27.07, 0.7, (1.85478, 24.8)),  # 15
        (8.227, 0.55, None),
        (14.036, 1.17, (1.91082, 35.3)),
        (31.141, 2.86, None),
        (INF, 5.99, None),  # 19: stop
        (21.347, 2.7, (1.58313, 59.4)),  # 20
        (-13.971, 0.2, None),
        (-14.044, 0.6, (1.69895, 30.1)),
        (-43.495, d23, None),
        (-27.858, 0.6, (1.497, 81.5)),
        (67.925, d25, None),  # 25
        (15.819, 3.66, (1.497, 81.5)),
        (112.668, 3.09, None),
        (INF, 2.39, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9880376B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
