"""US10732392B2/example-3: zoom lens, 29 elements, 14.48 to 1274.17 mm, f/3.62 to 11.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d9, d19, d28
    1: (14.48, 3.62, 0.89, 166.55, 3.22),
    2: (135.83, 4.02, 74.39, 70.58, 25.68),
    3: (1274.17, 11.94, 93.6, 0.53, 76.53),
}


def rows(d9, d19, d28):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (186.7505, 3.0, (1.53996, 59.46)),  # 1
        (134.6542, 15.27, (1.497, 81.54)),
        (-698.1398, 0.18, None),
        (167.7369, 5.07, (1.83481, 42.74)),
        (93.5908, 12.73, (1.43875, 94.66)),  # 5
        (426.1841, 9.76, None),
        (92.6006, 18.63, (1.43875, 94.66)),
        (-308.9753, 2.0, (1.48749, 70.24)),
        (254.8848, d9, None),
        (214.7822, 1.9, (1.72916, 54.09)),  # 10
        (58.3356, 13.47, None),
        (155.1103, 1.33, (1.744, 44.79)),
        (107.7589, 5.56, None),
        (1358.1287, 1.4, (1.72916, 54.68)),
        (19.9208, 5.01, (1.80518, 25.42)),  # 15
        (43.3179, 3.2, None),
        (-50.5184, 2.99, (1.80518, 25.42)),
        (-21.1475, 1.2, (1.804, 46.53)),
        (129.0276, d19, None),
        (77.2332, 4.39, (1.497, 81.54)),  # 20
        (-95.5727, 0.12, None),
        (80.0668, 2.07, (1.95375, 32.32)),
        (39.317, 5.3, (1.43875, 94.66)),
        (-171.6957, 0.12, None),
        (80.9011, 2.3, (1.43875, 94.66)),  # 25
        (1758.4933, 0.26, None),
        (72.2752, 4.14, (1.51633, 64.14)),
        (121.2152, d28, None),
        (INF, 0.95, None),  # 29: stop
        (88.8228, 1.87, (1.83481, 42.74)),  # 30
        (20.9569, 6.85, (1.51742, 52.43)),
        (-26.2174, 1.2, (1.51633, 64.14)),
        (-1355.5219, 3.99, None),
        (-123.8903, 0.8, (1.51633, 64.14)),
        (47.5074, 0.12, None),  # 35
        (18.6921, 3.16, (1.6668, 33.05)),
        (1738.7591, 0.7, None),
        (-74.3028, 0.8, (1.83481, 42.74)),
        (28.0156, 30.0, None),
        (33.5685, 2.94, (1.6398, 34.47)),  # 40
        (-46.7474, 0.12, None),
        (28.7543, 3.07, (1.497, 81.54)),
        (-34.2546, 0.8, (1.72916, 54.09)),
        (35.0772, 0.96, None),
        (58.6376, 1.2, (1.816, 46.62)),  # 45
        (37.4928, 3.43, None),
        (INF, 1.0, (1.5168, 64.2)),
        (INF, 5.66, None),
        (106.0277, 1.2, (1.8919, 37.13)),
        (12.365, 3.91, (1.497, 81.54)),  # 50
        (-25.186, 5.0, None),
        (INF, 1.0, (1.51633, 64.05)),
        (INF, 22.96, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10732392B2/example-3")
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
    # From surface 51, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[50:-1])
    )
print(json.dumps(out))
