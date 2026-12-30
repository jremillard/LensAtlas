"""Water immersion microscope objective with correction ring, 40x, NA 1.2, second form. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d6, d16, d21, d22
    1: (0.106, 0.316, 0.303, 0.14),
    2: (0.183, 0.239, 0.281, 0.17),
    3: (0.241, 0.181, 0.266, 0.19),
}


def rows(d6, d16, d21, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (6.312, 2.07, 1.72539),  # 1
        (9.039, 1.0, 1.59446),
        (4.371, 4.4036, None),
        (-4.94, 0.9, 1.64132),
        (22.548, 5.869, 1.43985),  # 5
        (-6.895, d6, None),
        (10.592, 4.554, 1.43985),
        (-51.212, 0.159, None),
        (865.32, 0.95, 1.73234),
        (7.717, 7.65, 1.43985),  # 10
        (-7.885, 0.95, 1.75844),
        (-16.908, 0.06, None),
        (16.078, 4.15, 1.48794),
        (-17.277, 0.95, 1.64132),
        (9.858, 6.0, 1.51976),  # 15
        (-14.227, d16, None),
        (6.876, 3.154, 1.59446),
        (18.04, 0.06, None),
        (3.76, 3.735, 1.88815),
        (0.918, 0.82, 1.46008),  # 20
        (INF, d21, 1.33419),
        (INF, d22, 1.52559),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11520131B2/table-4")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
