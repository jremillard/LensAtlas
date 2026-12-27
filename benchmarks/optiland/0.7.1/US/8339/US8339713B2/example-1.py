"""US8339713B2/example-1: zoom lens, 17 elements, 56.09 to 293.9 mm, f/4.63 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d29
    1: (56.09, 4.63, 14.76, 4.35, 39.77, 40.201572),
    2: (129.95, 4.91, None, 43.24, 24.45, 44.876334),
    3: (293.9, 5.88, None, 55.74, 2.35, 68.185191),
}


def rows(d5, d10, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (267.2708, 4.4, (1.5168, 64.1)),  # 1
        (-267.2701, 0.2, None),
        (76.5471, 2.0, (1.78472, 25.68)),
        (52.6873, 8.2, (1.497, 81.54)),
        (1207.6009, d5, None),  # 5
        (-246.6847, 1.2, (1.741, 52.67)),
        (19.6258, 3.8, (1.84666, 23.78)),
        (44.5733, 3.4, None),
        (-41.212, 1.2, (1.804, 46.57)),
        (-357.8603, d10, None),  # 10
        (INF, 1.8, None),  # 11: stop
        (70.0435, 3.1, (1.6968, 55.52)),
        (-211.0, 0.2, None),
        (69.6788, 3.1, (1.6968, 55.52)),
        (-230.0, 0.2, None),  # 15
        (52.691, 4.8, (1.497, 81.54)),
        (-52.6889, 1.2, (1.90366, 31.27)),
        (43.1764, 0.2, None),
        (29.0997, 4.6, (1.56384, 60.67)),
        (-547.7122, 17.2, None),  # 20
        (522.7391, 1.1, (1.7725, 49.61)),
        (17.943, 1.9, (2.00069, 25.46)),
        (28.0061, 3.2, None),
        (49.1627, 4.5, (1.64769, 33.8)),
        (-28.8622, 3.0, (1.72, 50.23)),  # 25
        (-52.2713, 2.8, None),
        (-26.8616, 4.0, (1.48749, 70.41)),
        (-15.4005, 1.0, (1.801, 34.96)),
        (-36.4531, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8339713B2/example-1")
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
