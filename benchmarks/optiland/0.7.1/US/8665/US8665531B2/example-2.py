"""US8665531B2/example-2: zoom lens, 19 elements, 72.49 to 200.68 mm, f/4.63 to 5.42. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d12, d16, d19, d26, d31
    1: (72.49, 4.63, 16.62, 3.54, 8.72, 3.09, 9.08, 12.7, 2.47),
    2: (135.49, 4.85, 9.07, 33.2, 3.8, 12.27, 4.82, 11.59, 3.58),
    3: (290.86, 5.85, 4.25, 60.03, 0.74, 18.93, 1.22, 1.13, 14.04),
    4: (100.36, 4.63, 12.16, 20.74, 6.4, 7.71, 6.78, 12.45, 2.73),
    5: (200.68, 5.42, 6.15, 47.76, 1.94, 16.67, 2.29, 7.97, 7.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 1.64081e-06, -4.9894e-09, -1.1979e-13),
}  # fmt: skip


def rows(d7, d12, d16, d19, d26, d31):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.85, None),  # 1
        (70.515, 2.2, (1.84666, 23.8)),
        (49.931, 0.8, (1.76498, 15)),
        (52.204, 10.0, (1.497, 81.6)),
        (-1398.871, 0.15, None),  # 5
        (94.712, 3.77, (1.51823, 59)),
        (207.983, d7, None),
        (-808.04, 1.1, (1.85026, 32.3)),
        (59.335, 2.02, None),
        (-51.523, 0.9, (1.804, 46.6)),  # 10
        (25.952, 3.19, (1.84666, 23.9)),
        (916.257, d12, None),
        (31.224, 1.3, (1.80518, 25.4)),
        (19.887, 5.87, (1.58313, 59.4)),
        (-66.502, 1.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-23.065, 1.9, (1.58913, 61.1)),
        (32.834, 2.56, (1.80518, 25.4)),
        (120.624, d19, None),
        (-396.032, 3.83, (1.58313, 59.4)),  # 20
        (-25.98, 0.15, None),
        (86.853, 5.16, (1.48749, 70.2)),
        (-23.136, 1.0, (1.84666, 23.9)),
        (-58.442, 0.15, None),
        (34.725, 3.64, (1.56384, 60.7)),  # 25
        (-358.624, d26, None),
        (-183.421, 1.1, (1.83481, 42.7)),
        (31.077, 1.43, None),
        (79.321, 4.38, (1.80518, 25.4)),
        (-27.814, 1.1, (1.83481, 42.7)),  # 30
        (47.494, d31, None),
        (38.31, 3.53, (1.51742, 52.4)),
        (67.143, 40.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665531B2/example-2")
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
