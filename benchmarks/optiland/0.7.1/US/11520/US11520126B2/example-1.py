"""US11520126B2/example-1: zoom lens, 18 elements, 26.589 to 36.328 mm, f/2.5 to 2.52. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 4000.0
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d15, d21, d39, d45
    1: (26.5886, 2.49783, 33.9321, 84.6241, 2.0, 16.5, 1.00963),
    2: (30.9499, 2.5055, None, 49.7399, 36.8497, 19.4102, 1.01451),
    3: (36.3282, 2.52219, None, 3.0, 60.4583, 25.4457, 1.00075),
}


def rows(d15, d21, d39, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (107.663, 3.5, (1.8081, 22.8)),  # 1
        (54.1071, 12.7337, None),
        (152.4707, 8.089, (1.80518, 25.5)),
        (-1497.1001, 2.0, None),
        (164.5447, 4.5052, (1.80518, 25.5)),  # 5
        (416.579, 0.2, None),
        (124.6884, 2.8, (1.72916, 54.7)),
        (45.9959, 9.6015, None),
        (624.8417, 2.5, (1.497, 81.6)),
        (54.2382, 14.0675, None),  # 10
        (-52.7361, 2.5, (1.497, 81.6)),
        (174.3652, 10.6469, None),
        (152.8205, 16.7399, (1.5168, 64.2)),
        (-60.476, 21.4025, None),
        (INF, d15, None),  # 15
        (75.1465, 3.6084, (1.497, 81.6)),
        (128.535, 5.9465, None),
        (312.1053, 2.2, (1.57501, 41.5)),
        (73.7892, 1.6418, None),
        (101.4408, 6.4896, (1.497, 81.6)),  # 20
        (-171.8468, d21, None),
        (INF, 2.7562, None),  # 22: stop
        (-70.1168, 2.0, (1.48749, 70.2)),
        (99.2968, 2.3375, None),
        (139.5027, 3.7542, (1.5927, 35.4)),  # 25
        (-142.4033, 21.8059, None),
        (INF, 30.0, None),
        (-8897.3785, 5.1483, (1.5927, 35.4)),
        (-102.6414, 6.2548, None),
        (75.037, 9.5138, (1.4586, 90.2)),  # 30
        (-153.2356, 1.0425, None),
        (-220.5178, 2.2, (1.83481, 42.7)),
        (65.6246, 2.6883, None),
        (109.4273, 10.6628, (1.437, 95.1)),
        (-68.2481, 1.2849, None),  # 35
        (-60.0868, 2.2, (1.738, 32.3)),
        (-126.9391, 0.2, None),
        (91.0618, 10.9781, (1.4586, 90.2)),
        (-98.9377, d39, None),
        (INF, 91.0, (1.5168, 64.2)),  # 40
        (INF, 1.0, None),
        (INF, 1.0, (1.47401, 65.4)),
        (INF, 1.0, None),
        (INF, 3.0, (1.50847, 61.2)),
        (INF, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11520126B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens = build(table, focal / f_number, angle or 0.0, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0))
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
