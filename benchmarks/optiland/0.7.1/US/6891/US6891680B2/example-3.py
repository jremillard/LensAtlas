"""Zoom lens, 24 elements, 204 to 392 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d16, d23, d28, d47
    1: (INF, 72.98056, 28.12323, 6.67272, 24.24142, 44.83193, 85.01905),
    2: (INF, 72.98056, 28.12323, 48.23853, 13.66375, 13.8438, 85.01905),
    3: (INF, 72.98056, 28.12323, 69.05568, 3.51157, 3.17881, 85.01905),
    4: (1564.4436, 99.07534, 2.02845, 6.67272, 24.24142, 44.83193, 85.01905),
    5: (1564.4436, 99.07534, 2.02845, 48.23853, 13.66375, 13.8438, 85.01905),
    6: (1564.4436, 99.07534, 2.02845, 69.05568, 3.51157, 3.17881, 85.01905),
}


def rows(d9, d14, d16, d23, d28, d47):
    """Surfaces 1 to 47: radius, thickness, index."""
    return [
        (INF, 4.0, 1.5168),  # 1
        (INF, 1.2, None),
        (374.1092, 5.3, 1.80384),
        (154.7822, 19.0, 1.49782),
        (-821.8595, 0.2, None),  # 5
        (158.3504, 11.5, 1.49782),
        (579.5842, 0.2, None),
        (194.6656, 11.0, 1.49782),
        (1705.8611, d9, None),
        (-303.7329, 2.9, 1.788),  # 10
        (144.5685, 9.0, None),
        (-316.2813, 4.0, 1.84666),
        (-206.3012, 2.9, 1.603),
        (461.6225, d14, None),
        (-1259.1676, 5.4, 1.84042),  # 15
        (-127.2577, d16, None),
        (-401.4289, 1.9, 1.6968),
        (134.8197, 2.05, None),
        (662.6791, 4.5, 1.84666),
        (-77.1176, 1.9, 1.64),  # 20
        (87.7254, 3.94, None),
        (-60.1053, 1.9, 1.64),
        (-205.3204, d23, None),
        (345.5976, 3.5, 1.603),
        (-345.5976, 0.5, None),  # 25
        (971.0425, 6.0, 1.603),
        (-45.2978, 1.9, 1.79504),
        (-87.2469, d28, None),
        (INF, 0.0, None),
        (118.1376, 2.0, 1.80384),  # 30
        (73.2281, 4.5, 1.603),
        (-646.0891, 0.1, None),
        (65.4667, 4.0, 1.603),
        (159.639, 22.0, None),
        (INF, 2.44, None),  # 35
        (440.216, 3.3, 1.84666),
        (-72.192, 1.6, 1.741),
        (57.121, 4.5, None),
        (-462.274, 1.6, 1.741),
        (110.561, 4.66, None),  # 40
        (302.8573, 4.0, 1.49782),
        (-90.4568, 0.1, None),
        (67.4726, 6.5, 1.64),
        (-67.4726, 1.7, 1.84666),
        (508.2043, 3.0, None),  # 45
        (INF, 2.0, 1.5168),
        (INF, d47, None),  # 47
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6891680B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
