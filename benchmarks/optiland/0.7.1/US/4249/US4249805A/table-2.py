"""Studio camera lens, wide angle, 12 elements, 18.491 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d14, d21
    1: (31.24962, 13.208),
    2: (30.76956, 13.68806),
}


def rows(d14, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (182.57774, 7.62, 1.613),  # 1
        (43.90136, 13.13688, None),
        (-1768.90172, 4.572, 1.613),
        (58.41492, 11.90752, None),
        (-125.63856, 4.572, 1.613),  # 5
        (104.24922, 7.23138, None),
        (122.72772, 4.572, 1.755),
        (51.43246, 32.48914, 1.702),
        (-82.36712, 0.635, None),
        (69.09054, 18.17624, 1.639),  # 10
        (-270.79956, 9.72058, None),
        (83.92414, 6.096, 1.678),
        (29.95168, 79.39786, None),
        (INF, d14, None),
        (76.86548, 3.81, 1.755),  # 15
        (43.72356, 4.0894, None),
        (146.8755, 12.39012, 1.532),
        (-26.8478, 3.81, 1.755),
        (-51.15052, 0.635, None),
        (66.2305, 10.16, 1.518),  # 20
        (-61.9633, d21, None),
        (INF, 65.9638, 1.517),
        (INF, 0.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249805A/table-2")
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
print(json.dumps(out))
