"""US8913328B2/table-10: zoom lens, 16 elements, 15.45 to 43.65 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d7, d12, d18, d33
    1: (15.45, 2.9, 17.5, 6.74, 1.2, 11.0, 6.34, 0.5349),
    2: (26.0, 2.9, 10.2, 4.12, 12.68, 7.23, 1.24, 0.53564),
    3: (43.65, 2.9, 6.0, 4.1, 18.81, 1.1, 1.26, 0.535334),
}


def rows(d5, d7, d12, d18, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (-113.316, 1.0, (1.63636, 35.4)),  # 1
        (41.549, 4.3, (1.497, 81.6)),
        (-91.198, 0.1, None),
        (63.331, 2.67, (1.48749, 70.4)),
        (-331.372, d5, None),  # 5
        (28.235, 3.29, (1.497, 81.6)),
        (616.586, d7, None),
        (-88.983, 1.0, (1.83481, 42.7)),
        (6.697, 1.95, (1.84666, 23.8)),
        (22.839, 0.84, None),  # 10
        (-22.543, 0.8, (1.72916, 54.7)),
        (125.794, d12, None),
        (INF, 0.4, None),  # 13: stop
        (-96.774, 1.39, (1.72916, 54.7)),
        (-31.637, 0.1, None),  # 15
        (25.863, 2.28, (1.48749, 70.4)),
        (-15.659, 0.8, (1.84666, 23.8)),
        (-33.388, d18, None),
        (13.719, 1.4, (1.497, 81.6)),
        (61.541, 0.1, None),  # 20
        (6.851, 2.25, (1.618, 63.4)),
        (25.616, 0.9, (1.54814, 45.8)),
        (4.995, 3.8, None),
        (28.111, 1.63, (1.7495, 35)),
        (-20.207, 0.91, None),  # 25
        (-9.14, 0.8, (1.72342, 38)),
        (14.468, 0.1, None),
        (10.992, 2.21, (1.48749, 70.4)),
        (-20.872, 6.09, None),
        (INF, 0.55, (1.51633, 64.1)),  # 30
        (INF, 2.02, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8913328B2/table-10")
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
