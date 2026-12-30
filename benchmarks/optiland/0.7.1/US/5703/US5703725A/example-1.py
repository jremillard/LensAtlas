"""TV camera zoom lens, 21 elements, 8.75 to 126.9 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.44  # no value depends on it

POSITIONS = {  # d8, d17, d20, d42
    1: (0.5906, 56.46, 1.5067, 2.7128),
    2: (38.9711, 12.2117, 7.3745, 2.7128),
    3: (51.9753, 3.1593, 3.4227, 2.7128),
}


def rows(d8, d17, d20, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (1710.2, 2.8, 1.7552),  # 1
        (112.7796, 5.7653, None),
        (205.6837, 11.75, 1.43875),
        (-158.5765, 7.3006, None),
        (91.5508, 12.4, 1.49782),  # 5
        (-375.557, 0.1, None),
        (57.9808, 8.0, 1.5924),
        (154.7114, d8, None),
        (142.0576, 0.9, 1.840421),
        (17.5913, 5.8, None),  # 10
        (-50.9553, 0.9, 1.840421),
        (26.6049, 0.1, None),
        (22.2776, 6.7, 1.6727),
        (-22.1115, 0.65, None),
        (-19.2022, 1.0, 1.86994),  # 15
        (29.0, 3.4, 1.860741),
        (-114.2127, d17, None),
        (-29.2573, 1.0, 1.840421),
        (46.8024, 3.4, 1.860741),
        (-219.7862, d20, None),  # 20
        (INF, 4.6, None),
        (-68.7288, 3.9, 1.51823),
        (-31.2427, 0.2, None),
        (67.1786, 6.0, 1.49782),
        (-87.592, 0.2, None),  # 25
        (69.291, 5.4, 1.4645),
        (-129.2852, 3.8, None),
        (-51.2578, 2.0, 1.79504),
        (-84.8131, 33.8849, None),
        (61.5864, 5.8, 1.4645),  # 30
        (-53.8209, 0.8, None),
        (-68.6635, 1.7, 1.86994),
        (47.2488, 7.4, 1.4645),
        (-41.2692, 0.2, None),
        (119.7097, 6.3, 1.50137),  # 35
        (-30.4299, 1.7, 1.86994),
        (-150.1397, 0.2, None),
        (38.1423, 4.6, 1.4645),
        (-337.1248, 10.0, None),
        (INF, 33.5, 1.5592),  # 40
        (INF, 12.7, 1.5168),
        (INF, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703725A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
