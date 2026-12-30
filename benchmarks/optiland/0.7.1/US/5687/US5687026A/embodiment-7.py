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
    1: (85.40954, 103.86945, 217.55117),
    2: (98.0679, 44.49729, 264.265027),
    3: (81.04018, 14.8112, 310.978903),
}


def rows(d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (410.9497, 5.6, 1.90265),  # 1
        (220.1384, 15.6, 1.49782),
        (-538.5614, 0.7, None),
        (173.9864, 13.3, 1.49782),
        (-7174.9744, 14.8, None),  # 5
        (162.1521, 5.6, 1.86994),
        (89.7858, 19.6, 1.593189),
        (689.1971, 21.84248, None),
        (714.1296, 4.4, 1.622801),
        (66.8957, 7.0, 1.80384),  # 10
        (83.5594, 12.0, None),
        (-99.7323, 4.4, 1.620409),
        (176.7269, 8.9, 1.805182),
        (-468.1068, d14, None),
        (INF, 7.1, None),  # 15
        (-147.3471, 4.4, 1.6172),
        (-797.0255, 4.4, None),
        (-341.6118, 13.3, 1.804109),
        (-55.3579, 3.6, 1.622801),
        (180.6234, d20, None),  # 20
        (797.7537, 18.0, 1.603001),
        (-53.7669, 4.0, 1.86994),
        (-223.9863, 2.0, None),
        (750.9742, 13.0, 1.49782),
        (-96.7622, 0.5, None),  # 25
        (607.7194, 8.0, 1.58144),
        (-435.415, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687026A/embodiment-7")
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
