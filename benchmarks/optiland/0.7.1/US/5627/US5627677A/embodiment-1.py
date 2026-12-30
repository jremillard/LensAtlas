"""Camera lens with converter that steadies the picture, 15 elements, 382.2 mm, f/3.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d24, d32
    1: (INF, 23.627, 54.276),
    2: (16178.8, 38.494, 39.402),
}


def rows(d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (INF, 4.0, 1.5168),  # 1
        (INF, 0.6, None),
        (117.215, 14.4, 1.49782),
        (9900.139, 0.3, None),
        (121.682, 16.8, 1.49782),  # 5
        (-409.936, 4.1, None),
        (-335.168, 4.7, 1.7495),
        (478.702, 34.72, None),
        (105.785, 3.5, 1.6968),
        (35.547, 14.4, 1.59319),  # 10
        (180.465, 5.042, None),
        (-13034.117, 6.6, 1.80384),
        (-80.574, 2.3, 1.58913),
        (119.999, 5.1, None),
        (-174.189, 2.3, 1.67025),  # 15
        (65.069, 15.956, None),
        (147.298, 7.6, 1.49782),
        (-71.751, 2.5, None),
        (-54.416, 2.3, 1.80458),
        (-175.616, 9.4, None),  # 20
        (-269.771, 5.4, 1.74),
        (-66.843, 33.6, None),
        (INF, 2.0, 1.5168),
        (INF, d24, None),
        (262.037, 4.0, 1.54814),  # 25
        (-86.751, 0.2, None),
        (-322.74, 1.8, 1.84042),
        (42.5, 0.3, None),
        (39.8, 6.5, 1.59507),
        (-163.763, 3.0, None),  # 30
        (-58.281, 2.0, 1.84042),
        (-235.166, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5627677A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_converter"] = focal_length(build(table[24:32]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
