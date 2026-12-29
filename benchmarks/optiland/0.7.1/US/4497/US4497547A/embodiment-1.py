"""US4497547A/embodiment-1: zoom lens, 16 elements, 51.35 to 131.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d14, s14, d29
    1: (51.35, 3.5, 2.956, 27.727, 9.846, 8.846, 39.997),
    2: (90, 3.5, 24.277, 6.833, 9.418, 8.418, 39.997),
    3: (131.5, 3.5, 35.427, 2.852, 2.251, 1.251, 39.997),
}


def rows(d5, d11, d14, s14, d29):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (95.858, 1.7, (1.80518, 25.4)),  # 1
        (49.02, 8.0, (1.6779, 55.6)),
        (214.552, 0.1, None),
        (75.769, 5.0, (1.66672, 48.4)),
        (691.304, d5, None),  # 5
        (-708.168, 1.25, (1.6968, 55.6)),
        (22.809, 5.0, None),
        (-175.109, 1.15, (1.78797, 47.5)),
        (87.266, 0.5, None),
        (35.758, 3.1, (1.80518, 25.4)),  # 10
        (165.776, d11, None),
        (-51.423, 1.15, (1.67025, 57.6)),
        (81.327, 2.95, (1.67163, 38.9)),
        (-169.527, s14, None),
        (INF, d14 - s14, None),  # 15: stop
        (174.041, 3.25, (1.713, 54)),
        (-63.18, 0.1, None),
        (50.356, 5.0, (1.56384, 60.8)),
        (-70.071, 1.1, (1.79631, 41)),
        (229.755, 0.1, None),  # 20
        (25.187, 5.6, (1.51823, 59)),
        (-745.542, 1.0, None),
        (-262.417, 2.0, (1.79504, 28.6)),
        (37.552, 10.15, None),
        (111.689, 3.0, (1.5168, 64.1)),  # 25
        (-97.52, 20.85, None),
        (-18.386, 2.0, (1.67003, 47.1)),
        (-31.592, 0.1, None),
        (941.473, 4.55, (1.70154, 41)),
        (-72.586, d29, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4497547A/embodiment-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
