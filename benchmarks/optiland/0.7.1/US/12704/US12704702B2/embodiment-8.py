"""US12704702B2/embodiment-8: zoom lens, 23 elements, 185 to 582 mm, f/5.15 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d10, d13, d27, d32, d35, d37, d39
    1: (185.0, 5.15, 2.6, 28.76, 80.42, 3.02, 8.2, 14.88, 2.0, 43.9),
    2: (300.0, 5.7, 23.85, 31.57, 45.22, 2.84, 9.79, 13.16, 13.45, 43.9),
    3: (582.0, 6.48, 44.94, 25.72, 1.4, 4.21, 2.1, 30.01, 30.85, 44.56),
}


def rows(d5, d10, d13, d27, d32, d35, d37, d39):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (156.049, 11.59, (1.48749, 70.2)),  # 1
        (-496.261, 30.48, None),
        (145.397, 10.56, (1.43387, 95.1)),
        (-264.253, 2.0, (1.74951, 35.3)),
        (691.229, d5, None),  # 5
        (104.105, 3.0, (1.7552, 27.5)),
        (168.323, 1.8, (1.72916, 54.7)),
        (89.864, 3.5, None),
        (451.643, 1.65, (1.83481, 42.7)),
        (118.638, d10, None),  # 10
        (-113.512, 1.65, (1.6968, 55.5)),
        (90.699, 2.81, (1.92119, 24)),
        (226.24, d13, None),
        (90.565, 6.04, (1.437, 95.1)),
        (-209.408, 0.15, None),  # 15
        (59.188, 6.07, (1.497, 81.5)),
        (1009.241, 0.2, None),
        (44.835, 6.63, (1.497, 81.5)),
        (2019.829, 1.5, (1.91082, 35.2)),
        (108.557, 9.77, None),  # 20
        (INF, 7.71, None),  # 21: stop
        (117.629, 6.5, (1.84666, 23.8)),
        (-42.821, 1.4, (2.001, 29.1)),
        (29.226, 3.38, None),
        (41.959, 1.4, (2.0509, 26.9)),  # 25
        (27.197, 4.39, (1.65412, 39.7)),
        (-493.461, d27, None),
        (42.301, 4.96, (1.59551, 39.2)),
        (-41.477, 0.2, None),
        (-74.047, 1.2, (1.804, 46.5)),  # 30
        (26.655, 3.4, (1.65412, 39.7)),
        (1794.563, d32, None),
        (180.718, 2.25, (1.6134, 44.3)),
        (-66.401, 1.2, (1.59282, 68.6)),
        (28.364, d35, None),  # 35
        (-42.457, 1.3, (1.497, 81.5)),
        (449.975, d37, None),
        (-1546.985, 5.41, (1.6134, 44.3)),
        (-56.851, d39, None),
        (INF, 1.3, (1.544, 66.3)),  # 40
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12704702B2/embodiment-8")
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
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
print(json.dumps(out))
