"""US9400374B2/embodiment-4: zoom lens, 28 elements, 9.8 to 646.8 mm, f/1.8 to 3.25. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d12, d21, d23, d35
    1: (9.8, 1.8, 29.3, 3.89, 0.95, 243.36, 2.36),
    2: (13.41, 1.79, 22.3, 30.67, 3.33, 211.85, 4.71),
    3: (65.33, 1.79, 4.81, 118.89, 0.99, 105.27, 25.42),
    4: (646.8, 3.25, 0.49, 161.43, 0.95, 1.0, 87.18),
}


def rows(d12, d21, d23, d35):
    """Surfaces 1 to 55: radius, thickness, (index, Abbe number)."""
    return [
        (615.18, 11.01, (1.43387, 95.1)),  # 1
        (-7243.094, 1.0, None),
        (-23330.131, 5.0, (1.90366, 31.3)),
        (526.419, 3.8, None),
        (817.499, 15.85, (1.43387, 95.1)),  # 5
        (-761.139, 18.75, None),
        (385.753, 18.12, (1.43387, 95.1)),
        (-2086.26, 0.25, None),
        (233.992, 18.08, (1.43387, 95.1)),
        (929.47, 0.25, None),  # 10
        (162.844, 17.31, (1.43387, 95.1)),
        (338.518, d12, None),
        (378.473, 1.45, (1.883, 40.8)),
        (44.631, 4.99, None),
        (255.924, 1.38, (1.883, 40.8)),  # 15
        (95.198, 6.49, None),
        (-60.966, 1.38, (1.816, 46.6)),
        (90.624, 6.13, (1.95906, 17.5)),
        (-121.614, 1.7, None),
        (-85.522, 1.6, (1.816, 46.6)),  # 20
        (141.042, d21, None),
        (139.576, 6.25, (1.62041, 60.3)),
        (-155.801, d23, None),
        (596.624, 9.01, (1.5924, 68.3)),
        (-110.455, 0.2, None),  # 25
        (164.319, 11.81, (1.497, 81.5)),
        (-132.141, 1.77, None),
        (-107.29, 2.5, (1.72047, 34.7)),
        (-151.977, 0.2, None),
        (89.942, 2.5, (1.84666, 23.9)),  # 30
        (56.775, 0.12, None),
        (55.595, 11.77, (1.497, 81.5)),
        (281.579, 0.2, None),
        (140.356, 5.45, (1.48749, 70.2)),
        (537.023, d35, None),  # 35
        (INF, 4.5, None),  # 36: stop
        (-72.957, 1.8, (1.816, 46.6)),
        (64.621, 0.2, None),
        (34.831, 7.62, (1.80809, 22.8)),
        (98.231, 6.09, None),  # 40
        (-48.924, 2.0, (1.883, 40.8)),
        (88.891, 14.26, (1.84666, 23.8)),
        (-532.333, 4.55, None),
        (521.296, 6.95, (1.48749, 70.2)),
        (-71.997, 0.2, None),  # 45
        (-361.104, 2.1, (1.834, 37.2)),
        (41.094, 11.41, (1.60311, 60.6)),
        (-41.792, 0.2, None),
        (110.655, 8.37, (1.48749, 70.2)),
        (-38.599, 2.1, (1.834, 37.2)),  # 50
        (-92.295, 0.2, None),
        (60.291, 2.96, (1.60311, 60.6)),
        (137.326, 2.0, None),
        (INF, 55.5, (1.51633, 64.2)),
        (INF, 9.56, None),  # 55
    ]


ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 11,
    7: 13,
    8: 15,
    9: 17,
    10: 18,
    11: 20,
    12: 22,
    13: 24,
    14: 26,
    15: 28,
    16: 30,
    17: 32,
    18: 34,
    19: 37,
    20: 39,
    21: 41,
    22: 42,
    23: 44,
    24: 46,
    25: 47,
    26: 49,
    27: 50,
    28: 52,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9400374B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = table[front]  # the rear surface, with air behind it
    pair = [table[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
