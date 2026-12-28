"""US12189098B2/example-2: zoom lens, 10 elements, 66 to 173 mm, f/4.12 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d9, d15, d17, d19
    1: (66.0, 4.12, 9.13, 1.66, 34.58, 19.12, 12.57, 19.19),
    2: (109.71, 4.84, 5.46, 19.08, 17.16, 21.46, 16.3, 13.12),
    3: (173.0, 4.84, 3.44, 33.33, 2.91, 19.82, 22.9, 8.15),
}


def rows(d6, d9, d15, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (187.144, 3.1, (1.497, 81.6)),  # 1
        (-187.144, 0.2, None),
        (37.843, 5.37, (1.59522, 67.7)),
        (224.478, 12.32, None),
        (-5366.802, 1.2, (2.001, 29.1)),  # 5
        (61.733, d6, None),
        (-182.674, 0.7, (1.883, 40.8)),
        (19.525, 1.77, (1.94594, 18)),
        (40.864, d9, None),
        (33.896, 3.93, (1.62299, 58.2)),  # 10
        (-50.266, 0.2, None),
        (38.215, 3.9, (1.59522, 67.7)),
        (-33.355, 0.8, (2.00069, 25.5)),
        (520.525, 0.71, None),
        (INF, d15, None),  # 15: stop
        (-33.703, 0.7, (1.59282, 68.6)),
        (18.434, d17, None),
        (56.45, 4.14, (1.95375, 32.3)),
        (-55.914, d19, None),
        (INF, 1.2, (1.51633, 64.1)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12189098B2/example-2")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
