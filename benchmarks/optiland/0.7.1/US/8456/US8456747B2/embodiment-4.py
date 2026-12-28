"""US8456747B2/embodiment-4: zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d16, d20, d23
    1: (8.0, 1.9, 34.51, 1.5, 0.15, 43.08, 5.55),
    2: (16.24, 1.9, 18.71, 19.32, 7.55, 15.27, 8.14),
    3: (32.98, 1.9, 9.47, 31.73, 0.71, 8.01, 9.84),
    4: (56.07, 1.9, 5.6, 37.98, 0.13, 3.02, 9.16),
    5: (136.0, 2.43, 2.32, 44.27, 0.15, 4.43, 1.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (127.576, 1.65807e-05, -2.90796e-08, -5.73587e-12, -7.47723e-14),
}  # fmt: skip


def rows(d11, d16, d20, d23):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-171.037, 2.2, (1.801, 35)),  # 1
        (115.786, 6.56, None),
        (146.333, 2.2, (1.84666, 23.8)),
        (84.999, 12.66, (1.43875, 95)),
        (-144.333, 0.5, None),  # 5
        (140.685, 8.8, (1.43387, 95.1)),
        (-209.278, 5.06, None),
        (109.169, 9.16, (1.72916, 54.7)),
        (-285.207, 0.15, None),
        (57.976, 5.42, (1.788, 47.4)),  # 10
        (103.504, d11, None),
        (206.067, 1.0, (1.83481, 42.7)),
        (13.384, 7.52, None),
        (-38.062, 5.21, (1.80809, 22.8)),
        (-11.618, 0.75, (1.816, 46.6)),  # 15
        (-104.121, d16, None),
        (27.521, 3.86, (1.51742, 52.4)),
        (-42.365, 1.0, None),
        (-29.744, 0.75, (1.834, 37.2)),
        (374.112, d20, None),  # 20
        (-23.271, 0.75, (1.755, 52.3)),
        (51.113, 2.56, (1.84666, 23.8)),
        (-210.359, d23, None),
        (INF, 1.34, None),  # 24: stop
        (437.682, 4.65, (1.67003, 47.2)),  # 25
        (-33.673, 0.2, None),
        (58.064, 3.33, (1.48749, 70.2)),
        (-696.382, 0.15, None),
        (90.654, 6.03, (1.50127, 56.5)),
        (-31.86, 1.2, (1.883, 40.8)),  # 30
        (-277.918, 33.0, None),
        (59.017, 5.34, (1.497, 81.5)),
        (-45.129, 0.49, None),
        (-124.139, 1.4, (1.834, 37.2)),
        (27.752, 5.43, (1.48749, 70.2)),  # 35
        (-149.661, 2.12, None),
        (49.151, 6.93, (1.50127, 56.5)),
        (-27.532, 1.4, (1.883, 40.8)),
        (-182.549, 1.32, None),
        (50.414, 4.77, (1.51742, 52.4)),  # 40
        (-75.36, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 7.83, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456747B2/embodiment-4")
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
