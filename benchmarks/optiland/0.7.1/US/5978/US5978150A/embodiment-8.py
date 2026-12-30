"""Zoom lens, 17 elements, 14.9 to 109 mm, f/2 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.75  # no value depends on it

POSITIONS = {  # d7, d14, d19, d24
    1: (0.235, 42.624, 1.781, 14.509),
    2: (7.933, 27.726, 12.032, 11.458),
    3: (10.283, 22.926, 15.291, 10.649),
    4: (14.558, 12.94, 22.745, 8.906),
    5: (16.083, 8.645, 26.762, 7.659),
    6: (15.969, 5.358, 35.491, 2.331),
}


def rows(d7, d14, d19, d24):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (43.517, 1.5, 1.80518),
        (27.8, 8.0, 1.62041),
        (129.101, 0.2, None),  # 5
        (37.068, 4.0, 1.6516),
        (83.553, d7, None),
        (48.423, 1.2, 1.7481),
        (17.371, 4.3, None),
        (226.333, 1.2, 1.77279),  # 10
        (54.698, 3.0, None),
        (-47.941, 3.2, 1.80518),
        (-20.0, 1.1, 1.6968),
        (-348.221, d14, None),
        (81.859, 2.7, 1.49782),  # 15
        (-23.5, 1.0, 1.80518),
        (-32.456, 0.2, None),
        (26.736, 2.0, 1.49782),
        (78.605, d19, None),
        (-182.084, 2.5, 1.80518),  # 20
        (-19.2, 1.0, 1.6172),
        (37.82, 3.9, None),
        (-15.77, 1.0, 1.744),
        (-78.341, d24, None),
        (-75.571, 3.5, 1.79631),  # 25
        (-26.078, 0.2, None),
        (620.811, 6.0, 1.49782),
        (-17.4, 1.2, 1.80518),
        (-41.721, 0.2, None),
        (43.004, 5.0, 1.49782),  # 30
        (-51.348, 36.917, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-8")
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))
