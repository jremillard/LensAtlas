"""US12704702B2/embodiment-2: zoom lens, 24 elements, 204 to 582 mm, f/5.15 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d7, d12, d15, d34, d37, d39, d41
    1: (204.0, 5.15, 2.6, 6.06, 84.08, 2.75, 32.01, 2.0, 47.9),
    2: (350.0, 5.7, 28.53, 8.29, 41.39, 5.3, 30.04, 18.1, 45.75),
    3: (582.0, 6.48, 47.44, 8.86, 1.4, 2.75, 40.92, 32.13, 43.9),
}


def rows(d7, d12, d15, d34, d37, d39, d41):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (194.596, 9.09, (1.48749, 70.2)),  # 1
        (-847.706, 0.2, None),
        (358.793, 5.1, (1.497, 81.5)),
        (-9722.189, 43.61, None),
        (164.846, 8.91, (1.43387, 95.1)),  # 5
        (-232.134, 2.0, (1.66565, 35.6)),
        (299.163, d7, None),
        (86.451, 2.46, (1.84666, 23.8)),
        (134.316, 1.8, (1.7725, 49.6)),
        (72.113, 3.54, None),  # 10
        (2673.406, 1.65, (1.7725, 49.6)),
        (130.175, d12, None),
        (-114.555, 1.65, (1.72916, 54.7)),
        (94.135, 3.4, (1.85883, 30)),
        (578.623, d15, None),  # 15
        (100.358, 5.47, (1.497, 81.5)),
        (-262.039, 0.15, None),
        (62.075, 6.19, (1.437, 95.1)),
        (14246.998, 0.2, None),
        (50.974, 6.48, (1.497, 81.5)),  # 20
        (-1348.868, 1.5, (1.91082, 35.2)),
        (104.784, 16.4, None),
        (INF, 6.83, None),  # 23: stop
        (85.94, 6.5, (1.85478, 24.8)),
        (-41.04, 1.4, (2.001, 29.1)),  # 25
        (31.921, 3.42, None),
        (46.614, 1.4, (2.0509, 26.9)),
        (28.77, 4.69, (1.70154, 41.2)),
        (-336.143, 1.7, None),
        (35.709, 5.42, (1.62004, 36.3)),  # 30
        (-54.26, 1.37, None),
        (-103.671, 1.2, (1.804, 46.5)),
        (29.018, 2.68, (1.65412, 39.7)),
        (77.015, d34, None),
        (-266.666, 2.3, (1.6935, 53.2)),  # 35
        (-35.138, 1.2, (1.59282, 68.6)),
        (31.939, d37, None),
        (-64.597, 1.3, (1.497, 81.5)),
        (-178.602, d39, None),
        (960.057, 4.31, (1.66565, 35.6)),  # 40
        (-83.955, d41, None),
        (INF, 1.3, (1.544, 66.3)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12704702B2/embodiment-2")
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
    # From surface 41, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[40:-1])
    )
print(json.dumps(out))
