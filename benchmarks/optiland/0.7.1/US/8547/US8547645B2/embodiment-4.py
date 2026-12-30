"""Camera lens, 8 elements, 59 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d16, d18
    1: (INF, 9.1317, 1.0643, 35.0017, 1.000188),
    2: (148.9395, 15.6779, 9.4755, 58.889, 1.000565),
    3: (95.6716, 3.6939, 23.8529, 76.4792, 1.000898),
}


def rows(d6, d12, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (46.282, 3.68, 1.757),  # 1
        (INF, 0.1, None),
        (31.4, 3.75, 1.883),
        (42.505, 1.9, None),
        (186.077, 1.76, 1.6727),  # 5
        (25.377, d6, None),
        (INF, 4.0, None),
        (-21.956, 1.34, 1.71736),
        (215.898, 9.45, 1.6968),
        (-32.424, 0.1, None),  # 10
        (184.91, 3.27, 1.834),
        (-68.965, d12, None),
        (-140.665, 3.0, 1.883),
        (-46.304, 4.9, None),
        (-34.821, 1.2, 1.72825),  # 15
        (-75.573, d16, None),
        (INF, 3.0, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547645B2/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
