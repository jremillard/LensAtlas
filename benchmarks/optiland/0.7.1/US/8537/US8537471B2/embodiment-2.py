"""US8537471B2/embodiment-2: zoom lens, 19 elements, 103.063 to 290.932 mm, f/4.21 to 5.77.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d8, d12, d14, d20, d28, d33, d35
    1: (
        103.0633,
        4.21382,
        5.8529,
        6.0139,
        6.7792,
        12.6197,
        19.9259,
        14.2471,
        2.1908,
        8.7916,
        16.382669,
    ),
    2: (
        173.1262,
        5.20034,
        None,
        32.7026,
        7.0703,
        14.0183,
        8.4175,
        7.6637,
        5.3654,
        21.9609,
        16.372003,
    ),
    3: (
        290.9321,
        5.77016,
        None,
        56.452,
        4.6603,
        16.1156,
        1.4945,
        0.7938,
        1.9895,
        39.338,
        16.359513,
    ),
}


def rows(d5, d8, d12, d14, d20, d28, d33, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (81.9694, 5.7026, (1.497, 81.6)),  # 1
        (INF, 1.2362, None),
        (65.2857, 1.3, (1.85135, 40.1)),
        (42.3791, 7.945, (1.497, 81.6)),
        (222.8853, d5, None),  # 5
        (-99.7418, 0.8, (1.7495, 35)),
        (38.0, 5.3014, (1.94595, 18)),
        (158.0225, d8, None),
        (156.8611, 2.161, (1.6779, 53.4)),
        (-64.8307, 1.3593, None),  # 10
        (-62.1005, 0.8567, (1.6668, 33.1)),
        (31.696, d12, None),
        (45.9427, 3.0894, (1.713, 53.9)),
        (-326.0794, d14, None),
        (INF, 0.2, None),  # 15: stop
        (38.6314, 0.8, (1.844, 24.8)),
        (20.6584, 5.1079, (1.56384, 60.8)),
        (-92.0287, 0.2, None),
        (63.5443, 1.5301, (1.834, 37.3)),
        (141.2954, d20, None),  # 20
        (212.9019, 0.8366, (1.92286, 20.9)),
        (309.288, 1.4994, None),
        (INF, 0.8, (1.91082, 35.2)),
        (30.0866, 0.7074, None),
        (361.5179, 1.2861, (1.94595, 18)),  # 25
        (-59.8324, 0.2, None),
        (-47.6966, 1.3492, (1.91082, 35.2)),
        (-161.3932, d28, None),
        (84.1088, 0.8, (1.91082, 35.2)),
        (21.3791, 3.0594, (1.64831, 33.8)),  # 30
        (-23.5693, 1.2899, None),
        (-22.5528, 1.7091, (1.91082, 35.2)),
        (56.4828, d33, None),
        (391.8115, 6.0, (1.84666, 23.9)),
        (-55.3825, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537471B2/embodiment-2")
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
