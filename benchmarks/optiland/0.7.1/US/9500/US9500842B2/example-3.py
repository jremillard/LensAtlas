"""US9500842B2/example-3: zoom lens, 16 elements, 12.4 to 21.6 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d12, d31
    1: (12.4, 4.1, 60.18, 31.25, 38.82),
    2: (17.0, 4.1, 51.84, 12.68, 47.32),
    3: (21.6, 4.1, 45.05, 2.02, 55.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.63488, -5.92565e-06, -2.22698e-09, -3.52898e-11, 9.36132e-14, -1.13043e-16, 0.0),
    6: (-3.6497, 4.35269e-05, -7.11321e-08, 2.1017e-10, -4.31046e-13, 5.27438e-16, -7.4037e-20),
    31: (-9.1628, 1.13483e-05, -8.65072e-09, 1.70277e-09, -1.34283e-11, 3.8867e-14, 0.0),
}  # fmt: skip


def rows(d12, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (52.263, 3.5, (1.883, 40.8)),  # 1
        (33.901, 9.0, None),
        (44.686, 3.5, (1.4971, 81.6)),
        (16.778, 8.5, None),
        (34.094, 2.8, (1.741, 52.6)),  # 5
        (21.772, 7.31, None),
        (58.936, 2.0, (1.497, 81.5)),
        (24.964, 8.61, None),
        (-63.417, 1.8, (1.497, 81.5)),
        (37.699, 3.31, None),  # 10
        (39.346, 6.36, (1.6134, 44.3)),
        (-83.133, d12, None),
        (26.485, 1.0, (1.85026, 32.3)),
        (15.747, 3.2, (1.61293, 37)),
        (7097.12, 5.5, None),  # 15
        (INF, 1.0, None),
        (INF, 1.62, None),  # 17: stop
        (133.78, 2.28, (1.51633, 64.1)),
        (-29.972, 1.85, None),
        (-25.907, 2.5, (1.83481, 42.7)),  # 20
        (45.537, 1.34, None),
        (19.321, 2.63, (1.62588, 35.7)),
        (166.683, 0.77, None),
        (30.506, 1.0, (1.83481, 42.7)),
        (12.26, 3.43, (1.497, 81.5)),  # 25
        (43.74, 1.1, None),
        (19.807, 5.03, (1.497, 81.5)),
        (-33.45, 0.1, None),
        (-58.693, 1.09, (1.816, 46.6)),
        (14.771, 5.95, (1.58313, 59.4)),  # 30
        (-40.357, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9500842B2/example-3")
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
