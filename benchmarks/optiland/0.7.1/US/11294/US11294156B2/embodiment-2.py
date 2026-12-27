"""US11294156B2/embodiment-2: zoom lens, 27 elements, 4.65 to 58.59 mm, f/1.86 to 2.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, d17, d26, d29
    1: (4.65, 1.86, 0.85, 53.9, 6.77),
    2: (16.51, 1.86, 37.39, 11.57, 12.57),
    3: (58.59, 2.67, 54.27, 5.76, 1.5),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (9.4467, -4.22439e-06, 4.14768e-06, -5.26324e-07, 7.1791e-08, -4.72372e-09, 1.35753e-10, 5.73046e-13, -1.36382e-13, 1.93247e-15, 6.9608e-17, -2.46055e-18, 1.86916e-20, 1.81718e-22, -2.44924e-24),
    7: (-0.604584, -2.03027e-06, 3.19512e-06, -4.85589e-07, 9.68769e-08, -1.14764e-08, 8.05227e-10, -2.93895e-11, 8.48914e-14, 5.03725e-14, -3.6183e-15, 1.80143e-16, -6.24996e-18, 1.24578e-19, -1.04249e-21),
}  # fmt: skip


def rows(d17, d26, d29):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (424.356, 2.6, (1.804, 46.5)),  # 1
        (32.015, 22.17, None),
        (-150.714, 1.9, (1.801, 35)),
        (46.49, 9.85, (1.84666, 23.8)),
        (375.38, 1.85, None),  # 5
        (211.371, 6.88, (1.6968, 55.5)),
        (-89.873, 4.3, None),
        (-249.863, 12.15, (1.43875, 94.7)),
        (-33.192, 1.8, (1.8919, 37.1)),
        (-62.693, 0.2, None),  # 10
        (-3225.028, 1.8, (1.801, 35)),
        (94.879, 12.61, (1.43875, 94.7)),
        (-61.925, 0.45, None),
        (-3263.871, 7.92, (1.43387, 95.1)),
        (-70.161, 0.45, None),  # 15
        (604.467, 6.79, (1.76385, 48.5)),
        (-88.933, d17, None),
        (82.878, 0.8, (1.95375, 32.3)),
        (16.202, 4.47, None),
        (-36.002, 0.8, (1.59522, 67.7)),  # 20
        (2429.003, 1.43, None),
        (-143.698, 5.37, (1.85478, 24.8)),
        (-13.495, 0.8, (1.883, 40.8)),
        (356.628, 0.2, None),
        (40.759, 2.68, (1.65412, 39.7)),  # 25
        (-357.221, d26, None),
        (-36.257, 0.8, (1.72916, 54.7)),
        (59.412, 2.41, (1.85478, 24.8)),
        (-2636.282, d29, None),
        (INF, 1.4, None),  # 30: stop
        (-366.763, 3.25, (1.801, 35)),
        (-47.205, 0.15, None),
        (161.27, 2.44, (1.6968, 55.5)),
        (-184.027, 0.15, None),
        (61.733, 6.17, (1.53172, 48.8)),  # 35
        (-39.979, 1.0, (1.95375, 32.3)),
        (-1031.875, 34.3, None),
        (200.913, 3.69, (1.6727, 32.1)),
        (-59.172, 0.5, None),
        (46.639, 0.9, (2.001, 29.1)),  # 40
        (22.158, 8.65, (1.52249, 59.8)),
        (-38.666, 2.23, None),
        (-27.303, 0.9, (1.883, 40.8)),
        (31.138, 6.55, (1.43875, 94.7)),
        (-47.871, 0.2, None),  # 45
        (54.072, 8.56, (1.48749, 70.2)),
        (-27.368, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.45, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11294156B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    # From surface 47, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[46:-1])
    )
print(json.dumps(out))
