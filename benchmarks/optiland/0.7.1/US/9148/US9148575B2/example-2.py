"""US9148575B2/example-2: zoom lens, 8 elements, 2.22 to 9.99 mm, f/1.43 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (2.22, 1.43, 41.6, 14.0, 1.5, 1.43, 0.486727),
    2: (4.99, 1.92, None, 4.4, 1.58, 4.33, 0.49023),
    3: (9.99, 2.8, None, 0.4, 2.06, 8.92, 0.49805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.62171e-03, -1.11145e-04, -4.67554e-06, 2.19677e-07),
    14: (0.0, 1.16177e-03, -1.88087e-04, 1.35738e-05, 0.0),
    15: (18.4011, -9.11143e-03, 1.36723e-03, -7.12965e-06, 0.0),
    16: (0.0, -8.15666e-03, 1.78403e-03, -1.0165e-04, -3.23662e-06),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (11.105, 0.45, (1.883, 40.8)),  # 1
        (4.324, 2.66, None),
        (-10.868, 0.45, (1.713, 53.9)),
        (21.452, 0.15, None),
        (13.18, 0.91, (1.95906, 17.5)),  # 5
        (74.58, d6, None),
        (INF, 0.15, None),  # 7: stop
        (6.441, 1.88, (1.651, 56.2)),
        (39.955, 0.15, None),
        (5.474, 2.7, (1.497, 81.5)),  # 10
        (-8.868, 0.4, (1.90366, 31.3)),
        (6.816, 0.79, None),
        (4.0, 2.5, (1.58313, 59.4)),
        (-8.842, d14, None),
        (-11.359, 0.5, (1.5311, 56)),  # 15
        (27.326, d16, None),
        (INF, 0.6, (1.51633, 64.1)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9148575B2/example-2")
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
