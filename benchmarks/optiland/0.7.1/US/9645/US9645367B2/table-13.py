"""US9645367B2/table-13: zoom lens, 17 elements, 153.69 to 439.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d8, d15, d24, d31; F/4 is assumed, no result depends on it
    1: (153.69, 4.0, 7.429, 54.983, 33.852, 22.471, 49.156874),
    2: (260.0, 4.0, 68.732, 28.314, 25.901, 14.25, 65.327735),
    3: (439.5, 4.0, 121.137, 11.274, 12.241, 1.6, 91.643616),
}


def rows(d5, d8, d15, d24, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (252.584, 3.1, (1.8061, 40.9)),  # 1
        (116.42, 9.566, (1.497, 81.6)),
        (3346.979, 0.1, None),
        (156.028, 8.668, (1.497, 81.6)),
        (-1042.449, d5, None),  # 5
        (113.388, 4.558, (1.72825, 28.5)),
        (-499.442, 1.55, (1.7432, 49.3)),
        (61.92, d8, None),
        (71.297, 4.197, (1.497, 81.6)),
        (4696.152, 2.019, None),  # 10
        (-82.677, 1.5, (1.7859, 44.2)),
        (124.339, 1.0, None),
        (69.926, 3.905, (1.7495, 35.3)),
        (241.306, 4.12, None),
        (INF, d15, None),  # 15: stop
        (156.185, 2.5, (1.76182, 26.5)),
        (72.867, 1.169, None),
        (135.095, 5.325, (1.48749, 70.2)),
        (-78.891, 0.1, None),
        (215.14, 6.978, (1.62299, 58.2)),  # 20
        (-41.25, 1.4, (1.79952, 42.2)),
        (-300.059, 0.1, None),
        (64.592, 5.335, (1.58913, 61.2)),
        (-196.277, d24, None),
        (124.996, 1.5, (1.83481, 42.7)),  # 25
        (40.795, 2.917, None),
        (1026.876, 5.521, (1.71736, 29.5)),
        (-39.392, 2.2, (1.497, 81.6)),
        (262.27, 18.075, None),
        (-45.243, 1.5, (1.816, 46.6)),  # 30
        (-130.11, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9645367B2/table-13")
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
