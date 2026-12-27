"""US8867144B2/embodiment-2: zoom lens, 23 elements, 71.8 to 194.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d10, d15, d20, d41
    1: (71.8, 2.9, 4.2635, 18.2735, 25.3011, 15.6989, 52.278058),
    2: (135.0, 2.9, 31.2149, 14.4022, 12.8457, 5.0743, 52.27723),
    3: (194.5, 2.9, 40.2635, 20.2735, 1.5, 1.5, 52.276274),
}


def rows(d7, d10, d15, d20, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (168.0695, 2.0, (1.8061, 33.27)),  # 1
        (86.389, 7.1516, (1.437, 95.1)),
        (335.2996, 0.2, None),
        (108.3062, 8.6332, (1.497, 81.61)),
        (-440.8938, 0.2, None),  # 5
        (87.358, 5.8682, (1.497, 81.61)),
        (258.769, d7, None),
        (-436.3849, 4.893, (1.90366, 31.31)),
        (-83.922, 1.5, (1.6968, 55.46)),
        (56.0461, d10, None),  # 10
        (373.3183, 1.5, (1.618, 63.39)),
        (36.5197, 4.5, (1.80518, 25.46)),
        (80.4129, 3.8423, None),
        (-66.4998, 1.5, (1.72916, 54.67)),
        (255.9223, d15, None),  # 15
        (181.0687, 4.5, (1.65844, 50.85)),
        (-144.4009, 0.2, None),
        (62.387, 7.7276, (1.48749, 70.44)),
        (-46.0414, 1.3, (1.83481, 42.72)),
        (-352.3157, d20, None),  # 20
        (INF, 11.6606, None),  # 21: stop
        (47.6896, 6.6162, (1.7291, 54.67)),
        (-209.7151, 0.2, None),
        (33.3934, 3.4765, (1.48749, 70.44)),
        (54.2887, 1.9564, None),  # 25
        (310.5595, 1.5, (1.8061, 33.27)),
        (23.124, 7.2903, (1.497, 81.61)),
        (-371.5104, 1.7, None),
        (71.6469, 3.8, (1.76182, 26.61)),
        (-79.4991, 1.0, (1.54072, 47.2)),  # 30
        (37.4048, 3.3284, None),
        (-81.8037, 1.0, (1.60342, 38.01)),
        (35.4101, 3.0, None),
        (68.1495, 3.1002, (1.72916, 54.67)),
        (-828.2488, 0.2, None),  # 35
        (210.7522, 3.4497, (1.497, 81.61)),
        (-71.1434, 2.2774, None),
        (-29.4822, 1.3, (1.91082, 35.25)),
        (-102.8778, 0.2, None),
        (232.6053, 4.0351, (1.84666, 23.78)),  # 40
        (-69.2522, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8867144B2/embodiment-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
