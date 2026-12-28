"""US7796344B2/example-5: zoom lens, 16 elements, 46.202 to 192.834 mm, f/3.97 to 5.84. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d24, d26, d30
    1: (46.2021, 3.96589, 13.4051, 1.2, 17.8126, 14.6195, 2.7154, 23.1848),
    2: (93.1218, 3.41298, 6.5844, 26.5739, 16.0634, 9.7262, 6.515, 18.871),
    3: (192.8345, 5.83505, 3.1782, 30.8067, 1.5284, 2.0014, 14.0847, 47.6345),
}


def rows(d5, d14, d24, d26, d30):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (101.8691, 1.2999, (1.84666, 23.8)),  # 1
        (66.3039, 5.9706, (1.497, 81.6)),
        (-228.109, 0.1, None),
        (35.3166, 5.1325, (1.48749, 70.4)),
        (86.3138, d5, None),  # 5
        (87.5005, 0.7256, (1.834, 37.3)),
        (18.8431, 3.6187, None),
        (25.4279, 2.3183, (1.84666, 23.8)),
        (79.8812, 10.3395, None),
        (-43.2081, 0.7, (1.68966, 53)),  # 10
        (31.9948, 0.1, None),
        (21.4871, 1.6787, (1.84666, 23.8)),
        (26.7997, 6.0442, None),
        (INF, d14, None),  # 14: stop
        (-894.9749, 1.958, (1.497, 81.6)),  # 15
        (-46.1527, 0.1, None),
        (-1236.8475, 1.7199, (1.497, 81.6)),
        (-64.6293, 0.1, None),
        (57.9208, 0.7, (1.92286, 20.9)),
        (40.6529, 2.7212, (1.497, 81.6)),  # 20
        (-69.3664, 0.1, None),
        (32.5689, 3.3117, (1.497, 81.6)),
        (-39.3657, 0.7, (1.883, 40.8)),
        (-108.4111, d24, None),
        (-70.5218, 0.7, (1.8042, 46.5)),  # 25
        (35.9903, d26, None),
        (64.1902, 2.3801, (1.7552, 27.5)),
        (-42.0966, 0.167, None),
        (42.2897, 0.9274, (1.83481, 42.7)),
        (18.4854, d30, None),  # 30
        (INF, 4.2, (1.5168, 64.2)),
        (INF, 1.01774, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7796344B2/example-5")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
