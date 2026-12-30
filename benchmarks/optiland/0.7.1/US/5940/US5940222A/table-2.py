"""Mirror telescope zoom for long-range cameras, 600 to 3200 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (103.9696, 6.9232, 2.3896),
    2: (27.651, 17.9878, 67.6435),
    3: (4.0, 105.2295, 4.0529),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
    2: (-10.139924,),
}  # fmt: skip


def rows(d8, d16, d19):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-421.5798282484, -158.75, "mirror"),  # 1
        (-219.3006502264, 105.23, "mirror"),
        (-8.5, 3.5, 1.71736),
        (-34.7768, 6.5, 1.67003),
        (-10.8449, 6.6527, None),  # 5
        (-199.1567, 10.0, 1.43875),
        (-11.8026, 3.0, 1.55836),
        (-31.8803, d8, None),
        (-150.6013, 5.165, 1.43875),
        (-72.8013, 3.0, 1.55836),  # 10
        (-104.8341, 1.0, None),
        (40.2247, 9.67, 1.43875),
        (-102.3383, 1.0, None),
        (128.1979, 3.0, 1.55836),
        (22.7906, 12.0, 1.43875),  # 15
        (-95.6686, d16, None),
        (-32.4758, 4.0, 1.43875),
        (-178.3732, 5.0, 1.55836),
        (-62.2693, d19, None),
        (INF, 12.5, 1.5168),  # 20
        (INF, 37.5, 1.5168),
        (INF, 8.0, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.5168),
        (INF, 5.7998, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940222A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
