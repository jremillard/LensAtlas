"""US8179609B2/embodiment-7: zoom lens, 20 elements, 8 to 166.98 mm, f/1.9 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d8, d15, d18, d22, d39
    1: (8.0, 1.9, 34.51, 1.07, 54.39, 7.94, 7.62, 8.007666),
    2: (14.77, 1.89, 20.42, 17.78, 24.79, 11.85, 16.6, 8.003291),
    3: (166.98, 2.7, 1.89, 50.23, 6.75, 2.13, 11.91, 8.036832),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (-73026.9, 1.11462e-05, 2.35118e-05, -7.04812e-07, -1.36122e-07, 1.01416e-08, -5.91701e-10, 1.05593e-10, -5.00012e-12, -2.43833e-13, 1.57249e-14),
}  # fmt: skip


def rows(d8, d15, d18, d22, d39):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (368.794, 2.54, (2.00069, 25.46)),  # 1
        (90.833, 4.88, None),
        (100.134, 11.23, (1.497, 81.5)),
        (-240.899, 3.34, None),
        (97.198, 8.19, (1.603, 65.4)),  # 5
        (-1316.184, 0.23, None),
        (59.85, 6.68, (1.755, 52.3)),
        (154.022, d8, None),
        (804.875, 0.95, (1.883, 40.8)),
        (13.904, 6.28, None),  # 10
        (-38.917, 6.12, (1.80809, 22.8)),
        (-12.57, 0.71, (1.883, 40.8)),
        (-112.709, 0.17, None),
        (29.756, 2.05, (1.6668, 33)),
        (50.381, d15, None),  # 15
        (-30.657, 0.71, (1.757, 47.8)),
        (48.1, 2.58, (1.84649, 23.9)),
        (-17017.414, d18, None),
        (-115.541, 3.18, (1.64, 60.1)),
        (-41.034, 0.14, None),  # 20
        (118.092, 3.19, (1.51633, 64.1)),
        (-104.777, d22, None),
        (INF, 1.9, None),  # 23: stop
        (47.423, 6.58, (1.51742, 52.4)),
        (-45.172, 0.95, (1.834, 37.2)),  # 25
        (-5163.262, 36.0, None),
        (252.852, 4.35, (1.53172, 48.8)),
        (-51.705, 0.15, None),
        (188.076, 0.76, (1.834, 37.2)),
        (24.393, 5.22, (1.50127, 56.5)),  # 30
        (400.804, 0.15, None),
        (35.434, 13.95, (1.48749, 70.2)),
        (-27.854, 0.8, (1.883, 40.8)),
        (219.767, 0.4, None),
        (46.653, 5.5, (1.56732, 42.8)),  # 35
        (-51.155, 4.28, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, d39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-7")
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
