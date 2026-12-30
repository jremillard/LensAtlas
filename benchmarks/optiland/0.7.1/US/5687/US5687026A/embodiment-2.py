"""Zoom lens, 16 elements, 200 to 400 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20, d27
    1: (14.71561, 103.65025, 217.557927),
    2: (27.37398, 44.27808, 264.271935),
    3: (10.34627, 14.59199, 310.986027),
}


def rows(d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (418.3777, 5.6, 1.90265),  # 1
        (253.8804, 15.6, 1.49782),
        (-619.7166, 0.7, None),
        (170.2781, 13.3, 1.49782),
        (6584.4841, 7.60718, None),  # 5
        (183.2964, 5.6, 1.86994),
        (90.787, 19.6, 1.593189),
        (2475.4565, 22.02611, None),
        (308.0347, 4.4, 1.622801),
        (57.7925, 7.0, 1.80384),  # 10
        (89.8879, 12.0, None),
        (-98.312, 4.4, 1.620409),
        (201.5, 8.9, 1.805182),
        (2880.8843, d14, None),
        (INF, 7.1, None),  # 15
        (-140.4946, 4.4, 1.6172),
        (-781.1864, 4.4, None),
        (-338.9649, 13.3, 1.804109),
        (-51.1934, 3.6, 1.622801),
        (177.0161, d20, None),  # 20
        (2608.8746, 18.0, 1.603001),
        (-53.56, 4.0, 1.86994),
        (-186.0331, 2.0, None),
        (747.423, 13.0, 1.49782),
        (-97.5172, 0.5, None),  # 25
        (378.4583, 8.0, 1.58144),
        (-1219.3173, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687026A/embodiment-2")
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
