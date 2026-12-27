"""US11106022B2/example-1: zoom lens, 30 elements, 20.018 to 775.681 mm, f/3.94 to 7.44. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d8, d15, d18, d57
    1: (20.018, 3.94, 4.989, 77.96, 101.048, 0.996984),
    2: (398.938, 4.42, 104.308, 33.621, 46.068, 0.998925),
    3: (775.681, 7.44, 105.234, 73.916, 4.846, 1.001077),
}


def rows(d8, d15, d18, d57):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (436.11535, 2.52, (1.51823, 58.96)),  # 1
        (124.19279, 16.898, (1.497, 81.54)),
        (-436.2591, 0.1, None),
        (237.32903, 2.5, (1.7725, 49.6)),
        (83.72232, 16.885, (1.497, 81.54)),  # 5
        (1183.62272, 0.1, None),
        (82.36512, 12.915, (1.497, 81.54)),
        (284.7928, d8, None),
        (34.22789, 1.2, (1.673, 38.26)),
        (19.47378, 10.844, None),  # 10
        (-72.83144, 4.785, (1.80518, 25.42)),
        (-27.19415, 1.01, (1.72916, 54.68)),
        (119.72453, 0.2, None),
        (30.15117, 4.196, (1.497, 81.61)),
        (67.31973, d15, None),  # 15
        (-64.32497, 1.01, (1.497, 81.61)),
        (25.80747, 2.076, (1.8044, 39.58)),
        (42.46081, d18, None),
        (246.63007, 4.028, (1.497, 81.61)),
        (-57.7891, 0.1, None),  # 20
        (45.10523, 6.27, (1.497, 81.61)),
        (-52.05909, 1.2, (1.788, 47.37)),
        (-1461.44796, 0.1, None),
        (38.14722, 3.983, (1.717, 47.93)),
        (1604.43173, 2.624, None),  # 25
        (INF, 4.393, None),  # 26: stop
        (133.43832, 1.031, (1.881, 40.14)),
        (46.75089, 2.318, None),
        (-151.8444, 1.2, (1.90043, 37.37)),
        (64.78687, 2.514, None),  # 30
        (-38.78827, 1.2, (1.90043, 37.37)),
        (251.6441, 0.255, None),
        (58.08173, 3.027, (1.497, 81.61)),
        (-81.0809, 3.649, None),
        (111.1679, 3.029, (1.51742, 52.15)),  # 35
        (-57.1474, 0.1, None),
        (126.6977, 2.028, (1.90366, 31.31)),
        (-253.05051, 0.336, None),
        (60.28116, 2.0, (1.91082, 35.25)),
        (16.1662, 5.321, (1.62004, 36.26)),  # 40
        (-198.63416, 0.109, None),
        (51.74418, 1.2, (1.7725, 49.6)),
        (25.46098, 20.827, None),
        (-21.27955, 0.6, (1.603, 65.44)),
        (-99.89665, 0.1, None),  # 45
        (42.90482, 4.051, (1.51823, 58.96)),
        (-39.02365, 0.1, None),
        (37.48681, 1.2, (1.90366, 31.31)),
        (21.86902, 1.349, None),
        (25.86405, 4.202, (1.5168, 64.2)),  # 50
        (-54.83159, 3.469, None),
        (-79.24844, 1.0, (1.881, 40.14)),
        (40.95584, 5.132, None),
        (60.65549, 2.257, (1.92286, 20.88)),
        (-246.60843, 18.332, None),  # 55
        (INF, 1.0, (1.51633, 64.14)),
        (INF, d57, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11106022B2/example-1")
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
    # From surface 55, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[54:-1])
    )
print(json.dumps(out))
