"""US11520126B2/example-9: zoom lens, 19 elements, 87.426 to 165.27 mm, f/2.49 to 2.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d18, d39, d45
    1: (87.4258, 2.48584, 11.3587, 2.0, 48.3953, 16.5091, 0.411965),
    2: (120.1787, 2.49939, None, 21.1127, 22.9172, 22.8744, -0.149209),
    3: (165.2702, 2.50123, None, 41.285, 2.0, 23.6194, -1.196829),
}


def rows(d8, d18, d39, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (162.1425, 10.0234, (1.497, 81.6)),  # 1
        (-263.0639, 0.2, None),
        (302.1001, 3.7377, (1.72916, 54.7)),
        (975.4174, 3.3406, None),
        (-326.7942, 3.0, (1.5927, 35.4)),  # 5
        (86.8398, 0.8486, None),
        (89.786, 7.4898, (1.8042, 46.5)),
        (386.6735, d8, None),
        (133.7793, 4.9217, (1.738, 32.3)),
        (7926.0056, 8.2588, None),  # 10
        (267.7651, 2.0, (1.5168, 64.2)),
        (73.7733, 4.4115, None),
        (-154.9122, 2.0, (1.5168, 64.2)),
        (51.8333, 6.4582, None),
        (-68.8048, 2.0, (1.5168, 64.2)),  # 15
        (308.0358, 9.8438, None),
        (136.4113, 3.9202, (1.5927, 35.4)),
        (INF, d18, None),
        (INF, 17.5425, None),  # 19: stop
        (185.0889, 7.4513, (1.497, 81.6)),  # 20
        (-94.3087, 1.7236, None),
        (-69.9549, 2.2, (1.673, 38.3)),
        (-142.0263, 4.3518, None),
        (81.8745, 7.408, (1.5927, 35.4)),
        (-469.3507, 6.5141, None),  # 25
        (-203.2278, 2.2, (1.673, 38.3)),
        (86.7912, 0.9116, None),
        (98.1618, 9.7425, (1.4586, 90.2)),
        (-87.2016, 32.7003, None),
        (55.1161, 2.2, (1.738, 32.3)),  # 30
        (50.439, 13.2363, None),
        (-50.2682, 2.2, (1.58144, 40.7)),
        (160.3233, 3.4755, None),
        (-512.4664, 5.0397, (1.738, 32.3)),
        (-109.0424, 0.2, None),  # 35
        (165.0072, 9.7815, (1.4586, 90.2)),
        (-92.3468, 0.2, None),
        (90.2342, 8.5335, (1.4586, 90.2)),
        (-483.456, d39, None),
        (INF, 91.0, (1.5168, 64.2)),  # 40
        (INF, 1.0, None),
        (INF, 1.0, (1.47401, 65.4)),
        (INF, 1.0, None),
        (INF, 3.0, (1.50847, 61.2)),
        (INF, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11520126B2/example-9")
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
