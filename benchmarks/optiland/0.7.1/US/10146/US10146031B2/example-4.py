"""US10146031B2/example-4: zoom lens, 26 elements, 12.239 to 489.556 mm, f/3.61 to 4.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d8, d18, d26
    1: (12.239, 3.61, 4.021, 163.234, 1.869),
    2: (65.454, 3.61, 83.415, 71.795, 13.913),
    3: (489.556, 4.6, 118.747, 5.184, 45.194),
}


def rows(d8, d18, d26):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (133.14176, 5.03, (1.5168, 64.2)),  # 1
        (82.49125, 22.25, (1.497, 81.54)),
        (-601.06843, 0.1, None),
        (139.37201, 5.0, (1.717, 47.93)),
        (72.44122, 18.305, (1.497, 81.54)),  # 5
        (-4113.43573, 2.867, None),
        (-344.1952, 5.665, (1.816, 46.62)),
        (-6341.28452, d8, None),
        (134.17545, 1.007, (1.62041, 60.29)),
        (31.89209, 7.556, None),  # 10
        (417.84153, 1.64, (1.6968, 55.53)),
        (21.91563, 5.436, (1.69895, 30.13)),
        (141.64978, 2.459, None),
        (-64.6985, 2.242, (1.62299, 58.16)),
        (586.93953, 2.38, None),  # 15
        (-43.13222, 2.351, (1.90043, 37.37)),
        (-28.1114, 2.474, (1.59522, 67.73)),
        (-1444.04878, d18, None),
        (66.50698, 3.857, (1.497, 81.54)),
        (-75.36381, 0.1, None),  # 20
        (81.76415, 1.888, (1.91082, 35.25)),
        (36.69615, 4.171, (1.497, 81.54)),
        (-161.90785, 0.1, None),
        (53.68571, 4.461, (1.497, 81.54)),
        (-51.9991, 1.0, (1.72916, 54.68)),  # 25
        (-271.59205, d26, None),
        (INF, 1.526, None),  # 27: stop
        (74.90521, 2.411, (1.6968, 55.53)),
        (10.26136, 3.929, (1.72047, 34.71)),
        (395.98956, 1.11, None),  # 30
        (-118.47524, 1.09, (2.001, 29.13)),
        (83.32558, 2.009, None),
        (13.13021, 1.878, (1.43875, 94.66)),
        (18.33754, 1.948, None),
        (-262.45194, 1.0, (2.001, 29.13)),  # 35
        (29.26778, 28.486, None),
        (5156.76161, 2.662, (1.84666, 23.78)),
        (-98.3978, 6.318, None),
        (93.63216, 2.483, (1.673, 38.15)),
        (-51.19149, 0.1, None),  # 40
        (66.82301, 1.01, (1.54072, 47.23)),
        (17.58742, 4.585, (1.497, 81.54)),
        (-32.04711, 0.2, None),
        (-28.63844, 2.718, (2.001, 29.13)),
        (-76.00618, 20.0, None),  # 45
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 6.363, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10146031B2/example-4")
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
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
print(json.dumps(out))
