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
    1: (0.6064, 56.4893, 1.6061, 2.7134),
    2: (38.9896, 12.241, 7.4739, 2.7134),
    3: (51.9911, 3.1886, 3.5221, 2.7134),
}


def rows(d8, d17, d20, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (2009.0255, 2.6, 1.7552),  # 1
        (114.1286, 5.6381, None),
        (217.5082, 11.75, 1.43875),
        (-152.9623, 7.2466, None),
        (90.5545, 12.5, 1.49782),  # 5
        (-363.6357, 0.1, None),
        (57.1644, 7.95, 1.5924),
        (144.4734, d8, None),
        (145.0, 0.9, 1.840421),
        (17.3239, 5.8, None),  # 10
        (-50.0122, 0.9, 1.840421),
        (27.9469, 0.1, None),
        (23.1761, 6.3, 1.6727),
        (-23.7337, 0.65, None),
        (-20.2516, 1.0, 1.86994),  # 15
        (28.0, 3.4, 1.860741),
        (-109.8183, d17, None),
        (-29.2506, 1.0, 1.840421),
        (46.8024, 3.4, 1.860741),
        (-219.4448, d20, None),  # 20
        (INF, 4.6, None),
        (-69.196, 3.9, 1.51823),
        (-31.1338, 0.2, None),
        (66.2411, 6.0, 1.49782),
        (-87.2663, 0.2, None),  # 25
        (68.8613, 5.4, 1.4645),
        (-139.681, 3.8, None),
        (-51.3652, 2.0, 1.79504),
        (-85.6608, 33.7995, None),
        (60.957, 5.8, 1.4645),  # 30
        (-53.761, 0.8, None),
        (-68.274, 1.7, 1.86994),
        (46.7517, 7.4, 1.4645),
        (-41.3056, 0.2, None),
        (119.565, 6.3, 1.50137),  # 35
        (-30.7503, 1.7, 1.86994),
        (-147.367, 0.2, None),
        (38.4765, 4.6, 1.4645),
        (-352.1965, 10.0, None),
        (INF, 33.5, 1.5592),  # 40
        (INF, 12.7, 1.5168),
        (INF, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703725A/example-2")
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
