"""US8537471B2/embodiment-1: zoom lens, 19 elements, 102.94 to 290.937 mm, f/4.1 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d19, d31, d33
    1: (102.9396, 4.10028, 5.8815, 11.1878, 5.5157, 21.0784, 14.1713, 7.4562, 16.010974),
    2: (173.1271, 5.2001, None, 36.2227, 8.8553, 10.2667, 8.5166, 20.4862, 16.042375),
    3: (290.9371, 5.77061, None, 56.534, 6.4361, 2.0018, 1.4697, 38.2836, 16.018214),
}


def rows(d5, d8, d13, d19, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (87.8691, 5.6414, (1.48749, 70.4)),  # 1
        (-1474.9162, 1.1604, None),
        (62.1131, 1.3, (1.834, 37.3)),
        (41.3678, 7.945, (1.497, 81.6)),
        (203.4637, d5, None),  # 5
        (-126.1651, 0.8, (1.74, 31.7)),
        (33.2971, 2.3992, (1.94595, 18)),
        (125.523, d8, None),
        (145.4907, 1.6104, (1.685, 49.2)),
        (-272.5171, 0.8001, (1.6668, 33.1)),  # 10
        (27.6425, 13.3143, None),
        (42.1952, 3.3686, (1.6825, 44.4)),
        (-203.149, d13, None),
        (INF, 0.9858, None),  # 14: stop
        (35.676, 0.8, (1.90681, 21.2)),  # 15
        (20.022, 4.6547, (1.5425, 62.9)),
        (-101.4241, 0.2, None),
        (78.8249, 1.7145, (1.6425, 58.1)),
        (-2496.6091, d19, None),
        (INF, 0.8, (1.91082, 35.2)),  # 20
        (25.0969, 0.8692, None),
        (-289.2896, 1.1382, (1.94595, 18)),
        (-39.6656, 0.8, (1.83481, 42.7)),
        (126.0419, 1.494, None),
        (29.7525, 1.8029, (1.7859, 43.9)),  # 25
        (280.893, 2.1252, None),
        (-325.6833, 0.8001, (1.91082, 35.2)),
        (27.0613, 3.1468, (1.64769, 33.8)),
        (-21.6053, 2.8177, None),
        (-18.7808, 0.8, (1.91082, 35.2)),  # 30
        (308.3518, d31, None),
        (INF, 3.0649, (1.94595, 18)),
        (-58.3682, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537471B2/embodiment-1")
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
