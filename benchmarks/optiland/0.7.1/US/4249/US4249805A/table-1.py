"""Studio camera lens, narrow angle, 10 elements, 55.474 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d16, d18
    1: (32.73552, 0.508, 24.19604),
    2: (28.067, 1.0922, 28.2575),
}


def rows(d11, d16, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (6192.02724, 7.62, 1.487),  # 1
        (196.62394, 13.30706, None),
        (-52.58308, 5.842, 1.785),
        (1018.83972, 8.73252, None),
        (-162.5092, 12.52982, 1.75),  # 5
        (-55.47614, 0.508, None),
        (63.58382, 15.748, 1.682),
        (693.12282, 21.6408, None),
        (53.89626, 10.668, 1.517),
        (25.16632, 64.28232, None),  # 10
        (INF, d11, None),
        (143.75892, 8.255, 1.755),
        (49.07026, 5.02412, None),
        (-270.16202, 9.95426, 1.517),
        (-23.59914, 3.81, 1.699),  # 15
        (-44.54398, d16, None),
        (99.822, 8.89, 1.613),
        (-55.83936, d18, None),
        (INF, 65.786, 1.517),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249805A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
