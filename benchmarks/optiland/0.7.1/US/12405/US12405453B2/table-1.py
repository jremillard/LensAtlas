"""US12405453B2/table-1: telephoto lens, 25 elements, 820 mm, f/5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 820 / 5.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (154.563, 14.23, (1.59522, 67.7)),  # 1
    (679.967, 120.54, None),
    (94.854, 14.3, (1.437, 95.1)),
    (-304.998, 0.17, None),
    (-287.507, 1.5, (1.8061, 33.3)),  # 5
    (74.518, 2.79, None),
    (74.498, 11.84, (1.437, 95.1)),
    (INF, 17.88, None),
    (67.13, 5.78, (1.89286, 20.4)),
    (126.373, 1.51, None),  # 10
    (70.327, 2.0, (1.834, 37.2)),
    (40.256, 10.32, (1.437, 95.1)),
    (136.385, 6.96, None),
    (INF, 5.0, None),  # 14: stop
    (-565.591, 1.6, (1.618, 63.4)),  # 15
    (60.054, 36.49, None),
    (100.609, 1.4, (1.89286, 20.4)),
    (65.895, 7.56, (1.51742, 52.4)),
    (-93.947, 1.0, None),
    (93.499, 5.02, (1.8061, 33.3)),  # 20
    (-121.235, 1.2, (1.53775, 74.7)),
    (36.546, 5.43, None),
    (-82.443, 1.2, (1.72916, 54.7)),
    (68.591, 3.01, None),
    (137.981, 4.68, (1.65412, 39.7)),  # 25
    (-1079.97, 6.25, None),
    (71.027, 10.18, (1.72047, 34.7)),
    (-58.536, 1.5, (1.8081, 22.8)),
    (-358.382, 2.0, None),
    (137.275, 1.4, (1.92286, 20.9)),  # 30
    (66.149, 6.02, (1.497, 81.5)),
    (-67.277, 4.78, None),
    (-90.283, 1.2, (1.7725, 49.6)),
    (21.745, 10.05, (1.71736, 29.5)),
    (-33.233, 0.55, None),  # 35
    (-25.355, 1.47, (1.72916, 54.7)),
    (33.912, 9.48, (1.54072, 47.2)),
    (-22.646, 0.1, None),
    (-36.033, 1.2, (1.6516, 58.5)),
    (45.606, 0.1, None),  # 40
    (39.716, 8.07, (1.738, 32.3)),
    (-26.727, 1.2, (1.92286, 20.9)),
    (-1863.408, 88.12, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12405453B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
