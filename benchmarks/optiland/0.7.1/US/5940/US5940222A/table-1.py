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

POSITIONS = {  # d7, d15, d18
    1: (90.9132, 4.0, 2.0),
    2: (25.414, 14.9275, 56.5726),
    3: (4.0, 90.9132, 2.0),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
    2: (-5.974761,),
    3: (-0.499454,),
}  # fmt: skip


def rows(d7, d15, d18):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-422.197453305, -159.7406, "mirror"),  # 1
        (-177.5161584083, 127.0005, "mirror"),
        (-6.106239282, 5.7755, 1.67003),
        (-9.0246, 8.7577, None),
        (-140.7635, 15.0, 1.43875),  # 5
        (-11.2018, 3.0, 1.55836),
        (-27.099, d7, None),
        (260.033, 5.165, 1.43875),
        (-106.2585, 2.5, 1.55836),
        (-186.5325, 1.0, None),  # 10
        (43.9105, 7.8116, 1.43875),
        (-91.1651, 1.0, None),
        (82.3824, 2.5, 1.55836),
        (20.605, 9.7747, 1.43875),
        (-122.9296, d15, None),  # 15
        (-45.4795, 2.5, 1.43875),
        (203.338, 3.3017, 1.55836),
        (-195.6349, d18, None),
        (INF, 12.5, 1.5168),
        (INF, 37.5, 1.5168),  # 20
        (INF, 0.1, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.5168),
        (INF, 5.7998, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940222A/table-1")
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
