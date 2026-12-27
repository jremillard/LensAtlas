"""US12704702B2/embodiment-4: zoom lens, 23 elements, 204 to 682.5 mm, f/5.15 to 7.65. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d10, d12, d26, d31, d34, d38
    1: (204.0, 5.15, 19.84, 36.84, 56.48, 2.89, 7.57, 3.62, 18.59),
    2: (300.0, 5.7, 32.4, 24.28, 41.63, 2.11, 8.28, 3.62, 33.5),
    3: (682.5, 7.65, 51.33, 5.35, 1.4, 1.94, 2.1, 27.83, 55.88),
}


def rows(d5, d10, d12, d26, d31, d34, d38):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (158.077, 11.31, (1.48749, 70.2)),  # 1
        (-509.174, 21.59, None),
        (125.655, 11.09, (1.43387, 95.1)),
        (-391.341, 2.0, (1.66565, 35.6)),
        (465.93, d5, None),  # 5
        (110.08, 1.65, (1.61997, 63.9)),
        (67.228, 6.32, None),
        (-142.124, 1.65, (1.72916, 54.7)),
        (68.545, 4.91, (1.84666, 23.8)),
        (321.092, d10, None),  # 10
        (-171.311, 1.8, (1.90366, 31.3)),
        (463.335, d12, None),
        (92.51, 7.28, (1.497, 81.5)),
        (-162.381, 0.15, None),
        (77.224, 6.55, (1.497, 81.5)),  # 15
        (-436.402, 0.2, None),
        (54.618, 8.24, (1.497, 81.5)),
        (-160.002, 1.5, (1.83481, 42.7)),
        (104.805, 4.75, None),
        (INF, 18.0, None),  # 20: stop
        (81.974, 6.01, (1.85478, 24.8)),
        (-41.584, 1.4, (2.001, 29.1)),
        (33.797, 4.92, None),
        (50.482, 1.4, (2.00069, 25.5)),
        (31.689, 4.85, (1.65412, 39.7)),  # 25
        (-523.338, d26, None),
        (41.853, 6.12, (1.54814, 45.8)),
        (-47.351, 0.2, None),
        (-94.947, 1.2, (1.6968, 55.5)),
        (26.092, 3.8, (1.65412, 39.7)),  # 30
        (138.243, d31, None),
        (145.141, 1.8, (1.6134, 44.3)),
        (-188.51, 1.2, (1.59282, 68.6)),
        (38.372, d34, None),
        (335.097, 2.31, (1.6134, 44.3)),  # 35
        (-45.404, 4.4, None),
        (-36.559, 1.3, (1.7725, 49.6)),
        (60.896, d38, None),
        (-181.598, 4.14, (1.738, 32.3)),
        (-57.611, 43.05, None),  # 40
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12704702B2/embodiment-4")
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
print(json.dumps(out))
