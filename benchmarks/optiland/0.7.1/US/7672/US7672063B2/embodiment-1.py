"""US7672063B2/embodiment-1: zoom lens, 16 elements, 10.51 to 107.09 mm, f/3.28 to 5.96. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d30, d36
    1: (10.51, 3.28, 1.3, 23.6285, 6.6447, 7.5, 0.5),
    2: (26.5, 4.21, 11.3721, 9.3108, 3.5657, 24.8227, 0.5001),
    3: (70, 5.68, 25.3721, 3.2698, 1.404, 44.1431, 0.5),
    4: (107.09, 5.96, 31.5703, 1.3, 0.5, 47.5279, 0.5),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (-2.2807, 0.00015442, -3.9805e-07, 2.0078e-09, -3.0622e-12),
    21: (0.5135, -4.1888e-05, -4.357e-07, -1.2708e-09, 4.6435e-11),
    23: (7.5733, 0.00018664, 1.2542e-06, -1.7918e-08, 4.8392e-10),
}  # fmt: skip


def rows(d5, d13, d21, d30, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (57.7179, 1.2, (1.94594, 17.98)),  # 1
        (43.838, 4.6, (1.497, 81.54)),
        (-367.5545, 0.5, None),
        (39.5427, 2.7, (1.6516, 58.55)),
        (80.5219, d5, None),  # 5
        (-1072.9737, 1.0, (1.75512, 45.6)),
        (11.4869, 3.5, None),
        (-129.1434, 0.85, (1.755, 52.32)),
        (16.0558, 0.1, None),
        (15.7169, 3.83, (1.8081, 22.76)),  # 10
        (-40.6186, 0.45, None),
        (-29.167, 0.85, (1.72916, 54.68)),
        (37.3505, d13, None),
        (INF, 0.5, None),  # 14: stop
        (20.4345, 2.4, (1.603, 65.44)),  # 15
        (-23.7829, 0.15, None),
        (67.0784, 3.1, (1.497, 81.54)),
        (-13.2031, 0.8, (1.883, 40.76)),
        (464.3896, 1.39, None),
        (-11.0324, 1.01, (1.8061, 40.73)),  # 20
        (-15.5968, d21, None),
        (18.1935, 2.98, (1.60602, 57.44)),
        (-22.9294, 0.55, None),
        (21.3242, 2.66, (1.603, 65.44)),
        (-27.0468, 0.8, (1.7725, 49.6)),  # 25
        (12.6639, 12.09, None),
        (80.9271, 2.51, (1.48749, 70.23)),
        (-29.6374, 1.01, None),
        (-16.8042, 0.8, (1.94594, 17.98)),
        (-18.2129, d30, None),  # 30
        (INF, 1.0, (1.5168, 64.12)),
        (INF, 1.5, None),
        (INF, 1.87, (1.5168, 64.12)),
        (INF, 0.4, None),
        (INF, 0.7, (1.5168, 64.12)),  # 35
        (INF, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7672063B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
