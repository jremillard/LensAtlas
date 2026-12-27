"""US9989742B2/table-11: zoom lens, 12 elements, 7.2 to 13.6 mm, f/3.55 to 4.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d2, d9, d11, d21, d23
    1: (7.2, 3.55, 48.495, 2.003, 16.478, 5.416, 8.177, 2.178177),
    2: (9.2, 3.93, None, 6.774, 9.353, 5.079, 10.868, 2.178191),
    3: (13.6, 4.76, None, 9.923, 1.6, 4.001, 16.551, 2.177599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.1413, 2.71136e-04, -1.43827e-06, 1.29997e-08, -7.11747e-11),
    6: (-4.2267, 2.90451e-04, -1.49834e-06, 1.79993e-08, -6.44088e-11),
    21: (0.7548, 1.63105e-04, 9.568e-07, 5.9125e-09, 3.58088e-11),
}  # fmt: skip


def rows(d2, d9, d11, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (39.4129, 6.5983, (1.5168, 63.88)),  # 1
        (32.2463, d2, None),
        (21.3416, 1.6, (1.69412, 53.35)),
        (9.1366, 8.51, None),
        (-101.6596, 1.0, (1.77387, 47.25)),  # 5
        (13.7116, 4.1, None),
        (42.4699, 1.0, (1.49782, 82.57)),
        (14.6837, 3.55, (1.834, 37.18)),
        (108.9141, d9, None),
        (72.2919, 1.35, (1.58144, 40.98)),  # 10
        (-43.039, d11, None),
        (INF, 0.8, None),  # 12: stop
        (14.4857, 2.0, (1.49782, 82.57)),
        (-14.0908, 0.8, (1.744, 44.8)),
        (33.6293, 1.33, None),  # 15
        (12.9152, 0.8, (1.85026, 32.35)),
        (10.0596, 3.15, (1.5168, 63.88)),
        (-23.5021, 4.44, None),
        (78.982, 4.0, (1.49782, 82.57)),
        (-8.9039, 1.0, (1.77387, 47.25)),  # 20
        (-50.0522, d21, None),
        (INF, 2.79, (1.5168, 64.11)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9989742B2/table-11")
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
