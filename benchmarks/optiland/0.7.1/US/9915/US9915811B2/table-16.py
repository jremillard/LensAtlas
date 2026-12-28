"""US9915811B2/table-16: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 25.017, 4.76, 25.512, 67.858842),
    2: (35.0, 4.6, 39.0, 15.078, 9.11, 16.772, 76.599503),
    3: (43.87, 4.6, 32.4, 7.178, 15.727, 6.242, 87.129257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.705e-06, -3.363e-10, 2.667e-12, -5.605e-15),
    29: (0.0, -3.038e-06, 1.496e-09, -4.796e-12, 4.379e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (67.231, 3.0, (1.816, 46.6)),  # 1
        (25.667, 0.2, (1.52972, 42.7)),
        (21.526, 9.05, None),
        (61.714, 1.65, (1.72916, 54.7)),
        (35.265, 9.01, None),  # 5
        (-73.925, 1.65, (1.618, 63.4)),
        (45.555, 5.35, None),
        (55.892, 9.67, (1.6134, 44.3)),
        (-107.223, d9, None),
        (67.588, 3.29, (1.5927, 35.3)),  # 10
        (210.129, 2.18, None),
        (133.613, 1.5, (1.8, 29.9)),
        (30.653, 6.61, (1.59551, 39.2)),
        (-170.797, 6.487, None),
        (60.717, 4.2, (1.43875, 95)),  # 15
        (-113.763, 1.45, None),
        (INF, d17, None),  # 17: stop
        (-153.492, 1.5, (1.816, 46.6)),
        (30.409, 4.84, (1.65412, 39.7)),
        (-85.686, 0.83, None),  # 20
        (-146.449, 1.5, (1.834, 37.2)),
        (88.637, 0.84, None),
        (72.008, 2.18, (1.80518, 25.4)),
        (218.003, d24, None),
        (33.784, 6.3, (1.762, 40.1)),  # 25
        (INF, 1.5, (1.83481, 42.7)),
        (22.07, 11.68, (1.497, 81.6)),
        (-54.28, 0.75, None),
        (-4942.873, 0.3, (1.52972, 42.7)),
        (-4942.873, 1.5, (1.834, 37.2)),  # 30
        (37.317, 7.17, (1.48749, 70.2)),
        (-102.018, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-16")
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
