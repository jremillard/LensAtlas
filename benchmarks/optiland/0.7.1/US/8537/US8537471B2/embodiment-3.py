"""US8537471B2/embodiment-3: zoom lens, 18 elements, 102.99 to 290.935 mm, f/4.21 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d9, d13, d19, d27, d32, d34
    1: (102.9898, 4.21434, 5.8727, 8.0933, 5.9925, 15.2912, 11.8476, 8.6848, 6.0878, 14.202907),
    2: (173.1271, 5.20002, None, 32.7338, 1.931, 13.4249, 8.8075, 1.6182, 22.0582, 14.228459),
    3: (290.9352, 5.77048, None, 53.334, 6.5429, 1.5006, 1.4568, 1.5967, 36.7596, 14.211288),
}


def rows(d5, d9, d13, d19, d27, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (98.2686, 5.3897, (1.48749, 70.4)),  # 1
        (-804.9274, 0.2959, None),
        (60.5231, 1.3, (1.88202, 37.2)),
        (42.3303, 7.945, (1.497, 81.6)),
        (253.6842, d5, None),  # 5
        (-119.8765, 0.8, (1.72825, 28.3)),
        (33.1677, 1.2645, None),
        (36.922, 4.1462, (1.94595, 18)),
        (329.3303, d9, None),
        (-801.4351, 0.8002, (1.67791, 55.5)),  # 10
        (29.3179, 9.1603, None),
        (35.1039, 4.9974, (1.68248, 48.2)),
        (-230.6744, d13, None),
        (37.3359, 0.8585, (1.94595, 18)),
        (19.9739, 2.539, None),  # 15
        (156.3487, 2.2561, (1.5924, 68.4)),
        (-256.9539, 0.3562, None),
        (22.7414, 5.485, (1.5425, 62.9)),
        (-51.259, d19, None),
        (INF, 1.4866, None),  # 20: stop
        (186.3616, 0.8, (1.91082, 35.2)),
        (23.6378, 2.2367, None),
        (-49.8282, 1.0586, (1.94595, 18)),
        (-24.9804, 0.8, (1.8503, 32.2)),
        (-131.714, 2.672, None),  # 25
        (36.5661, 2.8378, (1.7567, 36.3)),
        (-133.308, d27, None),
        (-167.4807, 0.8001, (1.91082, 35.2)),
        (23.5332, 2.5622, (1.64831, 33.8)),
        (-22.337, 3.7787, None),  # 30
        (-18.7439, 0.8005, (1.91082, 35.2)),
        (246.086, d32, None),
        (-1055.7317, 5.2648, (1.94595, 18)),
        (-50.115, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537471B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
