"""US8934047B2/embodiment-5: zoom lens, 23 elements, 7.9 to 165.9 mm, f/1.9 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23
    1: (7.9, 1.9, 34.85, 0.74, 54.77, 5.91),
    2: (165.9, 2.7, 1.9, 53.93, 5.42, 2.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (15.3525, -1.54706e-06, -2.97405e-08, 1.01594e-10, -1.98244e-13),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-369.587, 2.3, (1.801, 35)),  # 1
        (141.738, 6.06, None),
        (1457.606, 2.3, (1.72825, 28.5)),
        (108.138, 13.69, (1.43875, 94.9)),
        (-186.328, 0.4, None),  # 5
        (142.574, 9.33, (1.456, 90.3)),
        (-319.651, 0.52, None),
        (167.925, 8.81, (1.72916, 54.7)),
        (-248.635, 0.15, None),
        (64.169, 6.56, (1.7725, 49.6)),  # 10
        (133.457, d11, None),
        (82.269, 1.1, (1.83481, 42.7)),
        (16.56, 9.09, None),
        (-57.782, 4.5, (1.92286, 18.9)),
        (-28.384, 0.8, (1.83481, 42.7)),  # 15
        (68.869, 0.71, None),
        (30.859, 6.39, (1.69895, 30.1)),
        (-60.076, 9.93, None),
        (-43.379, 0.8, (1.883, 40.8)),
        (126.036, d20, None),  # 20
        (-28.27, 0.75, (1.7432, 49.3)),
        (46.672, 2.45, (1.84666, 23.8)),
        (-891.401, d23, None),
        (INF, 1.3, None),  # 24: stop
        (193.302, 5.02, (1.67003, 47.2)),  # 25
        (-48.648, 0.15, None),
        (-1546.554, 2.0, (1.56732, 42.8)),
        (-193.197, 0.15, None),
        (52.351, 7.18, (1.48749, 70.2)),
        (-35.189, 1.0, (1.883, 40.8)),  # 30
        (-127.497, 36.6, None),
        (44.582, 6.25, (1.48749, 70.2)),
        (-57.976, 0.91, None),
        (-203.971, 1.0, (1.883, 40.8)),
        (25.675, 7.21, (1.48749, 70.2)),  # 35
        (-158.827, 0.15, None),
        (32.65, 8.82, (1.48749, 70.2)),
        (-39.316, 1.0, (1.883, 40.8)),
        (-274.04, 0.34, None),
        (47.813, 3.24, (1.57501, 41.5)),  # 40
        (160.055, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.47, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934047B2/embodiment-5")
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
