"""US8456747B2/embodiment-1: zoom lens, 22 elements, 7.9 to 165.9 mm, f/1.9 to 2.68. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d11, d16, d18, d21
    1: (7.9, 1.9, 34.85, 0.7, 0.35, 57.13, 6.0),
    2: (16.91, 1.9, 18.02, 23.56, 2.26, 29.57, 8.79),
    3: (36.2, 1.9, 8.64, 38.95, 1.67, 12.42, 11.14),
    4: (77.5, 1.9, 4.06, 48.51, 2.01, 4.26, 9.41),
    5: (165.9, 2.68, 1.9, 53.88, 1.68, 7.22, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.555425, 4.31568e-06, -2.03508e-08, 8.73188e-11, -2.80126e-13),
}  # fmt: skip


def rows(d11, d16, d18, d21):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (-329.245, 2.3, (1.801, 35)),  # 1
        (249.707, 3.92, None),
        (3632.462, 2.3, (1.72825, 28.5)),
        (115.991, 13.27, (1.43875, 95)),
        (-164.753, 0.4, None),  # 5
        (148.803, 8.86, (1.456, 90.3)),
        (-267.585, 6.25, None),
        (133.728, 6.62, (1.72916, 54.7)),
        (-1936.997, 0.15, None),
        (65.273, 6.33, (1.7725, 49.6)),  # 10
        (146.815, d11, None),
        (60.869, 1.0, (1.883, 40.8)),
        (13.783, 6.68, None),
        (-30.565, 5.8, (1.80809, 22.8)),
        (-12.793, 0.75, (1.883, 40.8)),  # 15
        (182.256, d16, None),
        (49.356, 2.41, (1.69895, 30.1)),
        (-232.727, d18, None),
        (-28.8, 0.75, (1.7432, 49.3)),
        (40.674, 2.56, (1.84666, 23.8)),  # 20
        (-5282.872, d21, None),
        (INF, 1.3, None),  # 22: stop
        (194.399, 4.82, (1.65844, 50.9)),
        (-40.272, 0.15, None),
        (155.039, 2.44, (1.53172, 48.8)),  # 25
        (-456.105, 0.15, None),
        (54.034, 6.94, (1.48749, 70.2)),
        (-36.258, 1.0, (1.883, 40.8)),
        (-436.176, 36.6, None),
        (43.8, 5.93, (1.48749, 70.2)),  # 30
        (-57.57, 0.91, None),
        (-179.847, 1.0, (1.83481, 42.7)),
        (23.887, 7.39, (1.51633, 64.1)),
        (-91.878, 0.15, None),
        (51.827, 7.32, (1.497, 81.5)),  # 35
        (-29.619, 1.0, (1.883, 40.8)),
        (169.947, 0.34, None),
        (45.844, 5.3, (1.57501, 41.5)),
        (-60.117, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),  # 40
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.9, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456747B2/embodiment-1")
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
