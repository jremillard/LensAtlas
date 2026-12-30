"""Zoom lens for near objects at a fixed distance, 18 elements, magnification -0.025 to -0.12, f/3.6 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d17, d18, d24, d33
    1: (790.0861, 8.33469, 44.44477, 1.47689, 1.15604, 5.51057, 50.3843),
    2: (794.0861, 23.92179, 12.90847, 17.41609, 5.29134, 1.37477, 50.3843),
}


def rows(d7, d12, d17, d18, d24, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (110.9804, 1.5, 1.805182),
        (41.1963, 6.9, 1.623741),
        (-182.4525, 0.2, None),  # 5
        (43.3991, 4.6, 1.65844),
        (136.6342, d7, None),
        (1286.423, 1.0, 1.787971),
        (22.9487, 4.5, None),
        (45.5627, 4.8, 1.860741),  # 10
        (-491.2425, 1.0, 1.840421),
        (22.0868, d12, None),
        (29.6102, 4.0, 1.49782),
        (-21.7362, 1.0, 1.805182),
        (-28.5963, 0.2, None),  # 15
        (66.569, 1.5, 1.49782),
        (116.2056, d17, None),
        (INF, d18, None),
        (-182.788, 2.7, 1.805182),
        (-15.7572, 1.0, 1.620409),  # 20
        (69.8292, 3.5, None),
        (-14.4756, 1.0, 1.744429),
        (21.5904, 3.2, 1.79504),
        (112.5463, d24, None),
        (-38.3582, 2.1, 1.796681),  # 25
        (-30.5562, 0.2, None),
        (-81.3514, 1.0, 1.805182),
        (25.0636, 6.0, 1.49782),
        (-29.7894, 0.2, None),
        (58.0745, 3.9, 1.49782),  # 30
        (-85.9937, 0.2, None),
        (58.5071, 5.0, 1.49782),
        (-34.699, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-19")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
