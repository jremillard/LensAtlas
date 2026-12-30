"""Zoom lens for near objects at a fixed distance, 17 elements, 14.909 to 116.3 mm, f/2 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it
DISTANCE = 692.818  # of the object

POSITIONS = {  # d7, d14, d19, d24, d31
    1: (1.684, 42.613, 3.059, 13.407, 35.931),
    2: (10.229, 26.781, 12.604, 11.147, 35.931),
    3: (12.436, 22.046, 15.981, 10.299, 35.931),
    4: (16.185, 12.66, 23.871, 8.046, 35.931),
    5: (17.644, 8.447, 27.942, 6.728, 35.931),
    6: (18.985, 3.292, 35.017, 3.468, 35.931),
}


def rows(d7, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (53.816, 1.7, 1.80518),
        (30.5, 7.5, 1.62374),
        (252.285, 0.2, None),  # 5
        (43.433, 4.0, 1.72),
        (118.915, d7, None),
        (71.132, 1.2, 1.77279),
        (20.378, 4.3, None),
        (226.333, 1.2, 1.77279),  # 10
        (54.698, 3.0, None),
        (-50.126, 3.5, 1.80518),
        (-20.0, 1.1, 1.7481),
        (-211.086, d14, None),
        (67.0024, 3.0, 1.49782),  # 15
        (-17.2, 1.0, 1.80518),
        (-25.481, 0.2, None),
        (23.775, 2.0, 1.49782),
        (40.102, d19, None),
        (33.01, 1.1, 1.62041),  # 20
        (18.439, 3.5, None),
        (-14.235, 1.1, 1.6516),
        (21.863, 3.0, 1.80518),
        (-216.683, d24, None),
        (-68.813, 3.5, 1.78797),  # 25
        (-22.825, 0.2, None),
        (343.545, 6.5, 1.49782),
        (-18.0, 1.2, 1.80518),
        (-50.715, 0.2, None),
        (32.232, 5.0, 1.49782),  # 30
        (-110.644, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-14")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["bf_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["bf_5"] = focus(lens)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_6"] = focus(lens)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
