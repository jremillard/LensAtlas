"""US8928798B2/embodiment-4: zoom lens, 29 elements, 8.7 to 783 mm, f/1.84 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d10, d18, d28, d31
    1: (8.7, 1.84, 32.3, 2.78, 275.8, 5.0, 5.75),
    2: (300.95, 1.85, 1.05, 179.48, 51.99, 47.27, 10.6),
    3: (783.0, 4.0, 0.4, 188.78, 7.27, 69.41, 23.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-33.1784, 4.85819e-07, 3.51789e-10, -1.68716e-12, 3.64808e-15, -3.07339e-18),
    23: (0.0, 5.84293e-07, -4.01038e-10, 6.53077e-14, -3.78907e-17, 1.56357e-20),
    28: (0.0, 1.11803e-06, 5.84301e-10, 6.92895e-14, -1.1053e-16, 1.45955e-19),
}  # fmt: skip


def rows(d10, d18, d28, d31):
    """Surfaces 1 to 56: radius, thickness, (index, Abbe number)."""
    return [
        (4913.814, 6.0, (1.834, 37.2)),  # 1
        (360.389, 2.5, None),
        (376.37, 23.1, (1.43387, 95.1)),
        (-689.861, 25.0, None),
        (333.921, 23.8, (1.43387, 95.1)),  # 5
        (-938.93, 0.1, None),
        (241.759, 16.6, (1.43387, 95.1)),
        (723.005, 1.73, None),
        (193.694, 14.9, (1.497, 81.5)),
        (384.161, d10, None),  # 10
        (-158.566, 2.2, (2.0033, 28.3)),
        (46.861, 9.2, None),
        (-52.898, 1.45, (1.816, 46.6)),
        (104.705, 1.3, None),
        (113.759, 6.05, (1.95906, 17.5)),  # 15
        (-93.566, 0.2, None),
        (-184.255, 1.9, (1.72916, 54.7)),
        (890.239, d18, None),
        (66.065, 13.1, (1.497, 81.5)),
        (1879.479, 0.1, None),  # 20
        (83.098, 2.0, (1.80518, 25.4)),
        (70.716, 10.0, (1.497, 81.5)),
        (470.946, 0.1, None),
        (315.071, 2.0, (1.76182, 26.5)),
        (96.469, 9.8, (1.43875, 94.9)),  # 25
        (-339.388, 0.75, None),
        (172.661, 5.45, (1.497, 81.5)),
        (-216.299, d28, None),
        (131.508, 5.21, (1.80809, 22.8)),
        (-96.0, 1.4, (1.883, 40.8)),  # 30
        (48.331, d31, None),
        (INF, 5.0, None),  # 32: stop
        (-5810.445, 1.4, (1.883, 40.8)),
        (111.361, 0.2, None),
        (41.386, 3.05, (1.84666, 23.8)),  # 35
        (101.744, 7.0, None),
        (-39.026, 1.4, (1.85026, 32.3)),
        (-525.882, 2.0, None),
        (-81.335, 3.61, (1.84666, 23.8)),
        (-33.597, 1.8, (1.7859, 44.2)),  # 40
        (-119.74, 1.0, None),
        (INF, 14.89, (1.67003, 47.2)),
        (-73.127, 5.5, None),
        (-87.926, 3.53, (1.48749, 70.2)),
        (-38.785, 0.7, None),  # 45
        (279.862, 1.6, (1.8, 29.8)),
        (35.733, 5.24, (1.48749, 70.2)),
        (-128.445, 0.2, None),
        (-275.505, 4.65, (1.51823, 58.9)),
        (-30.567, 1.6, (1.834, 37.2)),  # 50
        (-57.078, 0.2, None),
        (43.842, 3.86, (1.48749, 70.2)),
        (23531.071, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),  # 55
        (INF, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928798B2/embodiment-4")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
