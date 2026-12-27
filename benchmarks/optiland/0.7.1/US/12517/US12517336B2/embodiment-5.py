"""US12517336B2/embodiment-5: zoom lens, 29 elements, 15 to 1380 mm, f/2.79 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d12, d19, d28
    1: (15.0, 2.79, 2.0, 286.19, 3.22),
    2: (154.8, 2.8, 152.0, 107.11, 32.29),
    3: (1380.0, 6.5, 188.29, 3.75, 99.36),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (0.0, 3.04852e-07, 7.47758e-07, -2.28681e-08, 9.29456e-09, -1.75909e-09, 2.2124e-10, -2.18764e-11, 1.75675e-12, -1.10726e-13, 5.18281e-15, -1.71256e-16, 3.78662e-18, -5.08309e-20, 3.15661e-22),
    21: (0.0, -1.41344e-07, 2.26284e-07, 8.13212e-10, -1.92133e-11, -1.39508e-12, 8.65737e-14, 3.33879e-16, -9.68992e-17, 1.3031e-18, 2.63049e-20, -3.70836e-22, 1.48323e-25, -3.24743e-25, 5.54447e-27),
    28: (0.0, 9.89211e-09, 5.46711e-07, -5.88461e-08, 7.38787e-09, -4.82342e-10, 1.45148e-11, 3.61333e-14, -1.16264e-14, -5.51003e-17, 1.20199e-17, 2.11899e-19, -2.51373e-20, 5.65576e-22, -4.23103e-24),
}  # fmt: skip


def rows(d12, d19, d28):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (600.879, 6.0, (1.64, 60.1)),  # 1
        (333.619, 0.5, None),
        (311.805, 28.32, (1.43387, 95.1)),
        (-801.556, 1.0, None),
        (516.417, 6.0, (1.65412, 39.7)),  # 5
        (213.809, 0.56, None),
        (214.295, 23.19, (1.43387, 95.1)),
        (1088.271, 26.62, None),
        (261.421, 16.51, (1.43387, 95.1)),
        (978.66, 5.24, None),  # 10
        (168.688, 17.83, (1.497, 81.5)),
        (373.075, d12, None),
        (18073.629, 2.0, (2.0033, 28.3)),
        (43.149, 12.0, None),
        (-37.88, 1.4, (1.788, 47.4)),  # 15
        (-2068.503, 9.7, (1.95906, 17.5)),
        (-51.34, 1.2, None),
        (-56.568, 2.0, (1.7725, 49.6)),
        (-212.324, d19, None),
        (100.457, 14.0, (1.59522, 67.7)),  # 20
        (-405.597, 0.5, None),
        (135.729, 12.0, (1.59522, 67.7)),
        (-846.967, 0.2, None),
        (257.076, 2.5, (1.85478, 24.8)),
        (64.828, 18.0, (1.59522, 67.7)),  # 25
        (-686.442, 0.5, None),
        (303.751, 6.5, (1.59522, 67.7)),
        (-800.0, d28, None),
        (INF, 4.87, None),  # 29: stop
        (-433.158, 1.4, (1.883, 40.8)),  # 30
        (58.721, 1.24, None),
        (36.715, 4.67, (1.8081, 22.8)),
        (243.948, 4.05, None),
        (-118.468, 1.4, (1.816, 46.6)),
        (99.411, 4.5, None),  # 35
        (37.644, 3.8, (1.497, 81.5)),
        (210.238, 3.92, None),
        (75.769, 1.2, (1.6779, 55.4)),
        (25.059, 6.23, None),
        (-64.374, 3.5, (1.497, 81.5)),  # 40
        (-25.982, 6.0, None),
        (-34.155, 1.2, (1.6779, 55.4)),
        (-10405.572, 7.31, None),
        (148.81, 3.77, (1.52841, 76.5)),
        (-51.58, 1.2, (1.64, 60.1)),  # 45
        (47.311, 3.2, None),
        (58.063, 4.8, (1.48749, 70.2)),
        (-23.263, 1.2, (1.6516, 58.5)),
        (-52.336, 4.57, None),
        (170.633, 5.7, (1.52841, 76.5)),  # 50
        (-20.435, 1.2, (1.64, 60.1)),
        (-124.04, 3.31, None),
        (129.758, 3.3, (1.48749, 70.2)),
        (-43.345, 10.0, None),
        (INF, 33.0, (1.60859, 46.4)),  # 55
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 13.85, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12517336B2/embodiment-5")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
