"""US12613398B2/example-1: zoom lens, 26 elements, 28 to 504 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d15, d24, d27
    1: (28.0, 2.8, 11.11, 1.48, 58.7, 15.83),
    2: (119.0, 2.8, 2.65, 45.13, 9.95, 20.93),
    3: (504.0, 5.0, 0.63, 63.49, 10.68, 1.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    30: (0.0, 1.55706e-06, -4.60684e-10, -2.6715e-12, 9.61772e-17),
}  # fmt: skip


def rows(d15, d24, d27):
    """Surfaces 1 to 49: radius, thickness, (index, Abbe number)."""
    return [
        (162.989, 7.97, (1.48749, 70.2)),  # 1
        (567.828, 0.2, None),
        (84.744, 16.35, (1.43387, 95.1)),
        (765.127, 10.79, None),
        (87.911, 2.8, (1.6516, 58.5)),  # 5
        (53.477, 15.43, (1.43875, 94.7)),
        (284.103, 4.46, None),
        (-2694.548, 2.5, (1.755, 52.3)),
        (65.679, 14.84, None),
        (86.386, 7.66, (1.43387, 95.1)),  # 10
        (-19497.657, 0.2, None),
        (68.663, 6.93, (1.43387, 95.1)),
        (278.5, 1.29, None),
        (125.59, 2.5, (1.6516, 58.5)),
        (95.113, d15, None),  # 15
        (93.477, 0.9, (1.75106, 43.1)),
        (18.345, 4.1, None),
        (211.167, 6.27, (1.673, 38.3)),
        (-15.453, 0.8, (1.618, 63.3)),
        (31.4, 0.46, None),  # 20
        (20.392, 3.53, (1.6134, 44.3)),
        (178.308, 1.7, None),
        (-33.689, 0.8, (1.53775, 74.7)),
        (65.976, d24, None),
        (-37.684, 0.8, (1.717, 47.9)),  # 25
        (36.983, 2.36, (1.84666, 23.8)),
        (197.567, d27, None),
        (INF, 0.5, None),  # 28: stop
        (49.692, 6.4, (1.59522, 67.7)),
        (-48.57, 0.1, None),  # 30
        (70.866, 4.07, (1.43875, 94.7)),
        (-81.368, 0.1, None),
        (72.002, 5.6, (1.43875, 94.7)),
        (-29.469, 0.9, (1.8061, 40.9)),
        (80.457, 35.27, None),  # 35
        (25.15, 4.72, (1.43875, 94.7)),
        (-104.27, 1.63, None),
        (1182.622, 0.8, (1.6516, 58.5)),
        (14.485, 3.46, (1.60342, 38)),
        (31.487, 7.72, None),  # 40
        (47.704, 0.8, (1.95375, 32.3)),
        (49.83, 2.28, (1.56732, 42.8)),
        (-867.359, 2.0, None),
        (68.352, 3.69, (1.54072, 47.2)),
        (-24.218, 0.8, (1.8592, 33)),  # 45
        (-175.463, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12613398B2/example-1")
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
