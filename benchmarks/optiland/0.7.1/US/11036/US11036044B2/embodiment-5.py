"""US11036044B2/embodiment-5: lens with several focus positions, 17 elements, 24.54 to 24.62 mm,
f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d26, d29, d31
    1: (24.54, 1.45, 41.4, 8.92, 4.44, 13.33),
    2: (24.46, 1.44, 41.5, 5.82, 7.54, 13.32),
    3: (24.62, 1.45, 41.31, 11.74, 1.62, 13.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.5766e-06, -9.40593e-09, 5.84881e-12, -3.17028e-14),
    23: (0.0, -1.09975e-05, -1.48146e-09, -9.36205e-12, -5.31145e-15),
}  # fmt: skip


def rows(d26, d29, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (61.88, 2.99, (1.83481, 42.7)),  # 1
        (27.026, 8.34, None),
        (71.747, 3.0, (1.58313, 59.4)),
        (25.706, 6.93, None),
        (92.706, 4.95, (1.883, 40.8)),  # 5
        (-127.713, 0.7, None),
        (-97.467, 2.5, (1.497, 81.5)),
        (39.023, 5.83, (1.83481, 42.7)),
        (-1070.546, 3.79, None),
        (46.333, 5.98, (1.83481, 42.7)),  # 10
        (-47.248, 1.9, (1.54814, 45.8)),
        (21.482, 5.07, None),
        (-53.687, 1.4, (1.65412, 39.7)),
        (197.561, 0.15, None),
        (29.239, 6.73, (1.43387, 95.1)),  # 15
        (-44.333, 2.59, None),
        (INF, 7.21, None),  # 17: stop
        (-17.904, 3.78, (1.60311, 60.6)),
        (-15.383, 2.15, (1.80518, 25.4)),
        (-48.206, 0.25, None),  # 20
        (97.922, 8.54, (1.618, 63.3)),
        (-29.308, 0.25, None),
        (-162.434, 5.28, (1.804, 46.6)),
        (-36.488, 2.77, None),
        (90.313, 2.54, (1.84666, 23.8)),  # 25
        (114.916, d26, None),
        (-2328.457, 1.5, (1.7725, 49.6)),
        (74.461, 7.03, (1.48749, 70.2)),
        (-94.128, d29, None),
        (-111.186, 1.5, (1.883, 40.8)),  # 30
        (-438.335, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11036044B2/embodiment-5")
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
