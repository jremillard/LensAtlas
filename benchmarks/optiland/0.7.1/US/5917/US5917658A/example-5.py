"""Zoom lens, 17 elements, 82 to 194.9 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15, d17, d22, d33
    1: (4.414, 9.0204, 43.2449, 10.5361, 60.002936),
    2: (30.3891, 6.4894, 28.8392, 1.5, 60.004296),
    3: (44.7483, 5.1854, 7.5425, 9.733, 60.006406),
}


def rows(d9, d15, d17, d22, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (149.9031, 4.763, 1.497),  # 1
        (400.8121, 0.1, None),
        (107.212, 2.0, 1.74),
        (69.5641, 6.1963, None),
        (69.6186, 2.05, 1.84666),  # 5
        (66.7952, 11.51, 1.497),
        (3637.1632, 0.1, None),
        (177.387, 4.264, 1.497),
        (910.6598, d9, None),
        (817.9745, 1.6, 1.7725),  # 10
        (52.6529, 5.888, None),
        (-146.0056, 2.0, 1.6583),
        (49.6098, 0.436, None),
        (51.3855, 6.396, 1.84666),
        (INF, d15, None),  # 15
        (-62.4737, 2.0, 1.7495),
        (-141.697, d17, None),
        (240.9969, 5.539, 1.6583),
        (-87.4035, 0.1, None),
        (103.975, 7.27, 1.497),  # 20
        (-70.6483, 1.85, 1.8061),
        (1132.4424, d22, None),
        (INF, 0.5, None),
        (50.5036, 6.63, 1.497),
        (2063.4959, 0.1, None),  # 25
        (44.4913, 3.648, 1.7865),
        (62.365, 8.056, None),
        (142.6521, 4.3, 1.64769),
        (30.9916, 20.138, None),
        (85.8115, 2.0, 1.801),  # 30
        (41.0796, 12.999, None),
        (60.7097, 5.402, 1.70154),
        (-329.4878, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5917658A/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
