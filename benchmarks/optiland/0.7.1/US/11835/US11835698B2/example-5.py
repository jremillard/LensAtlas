"""US11835698B2/example-5: zoom lens, 13 elements, 28.84 to 67.9 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d19, d21, d25
    1: (28.84, 2.91, 32.65, 51.62, 8.53, 7.27, 2.66, 10.08, 14.84),
    2: (39.87, 2.91, None, 30.19, 10.73, 5.07, 1.59, 13.54, 20.01),
    3: (67.9, 2.91, None, 0.78, 14.84, 0.95, 3.99, 15.88, 28.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.03705e-04, 1.85435e-07, 3.55118e-10, -1.06687e-11, 3.80401e-14),
    23: (0.0, -9.10151e-05, 2.5048e-07, -4.8916e-10, -1.47203e-12, 7.39486e-15),
}  # fmt: skip


def rows(d4, d9, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (-670.741, 1.75, (1.804, 46.6)),  # 1
        (37.1, 9.98, None),
        (57.526, 2.56, (1.98612, 16.5)),
        (80.942, d4, None),
        (55.761, 1.0, (1.68893, 31.1)),  # 5
        (31.691, 7.27, (1.72916, 54.7)),
        (-89.018, 0.12, None),
        (28.507, 1.87, (1.497, 81.5)),
        (32.548, d9, None),
        (-45.683, 1.0, (1.63636, 35.4)),  # 10
        (193.361, d11, None),
        (35.34, 5.48, (2.00069, 25.5)),
        (-236.182, 0.49, None),
        (INF, 2.34, None),  # 14: stop
        (-104.119, 1.15, (1.85478, 24.8)),  # 15
        (19.312, 6.73, (1.497, 81.5)),
        (-66.325, 0.15, None),
        (42.684, 2.91, (1.72916, 54.7)),
        (-223.15, d19, None),
        (-64.63, 0.95, (1.60342, 38)),  # 20
        (35.092, d21, None),
        (-93.365, 2.3, (1.5311, 55.9)),
        (-10000.0, 0.15, None),
        (155.537, 3.0, (1.95906, 17.5)),
        (-135.592, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11835698B2/example-5")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
