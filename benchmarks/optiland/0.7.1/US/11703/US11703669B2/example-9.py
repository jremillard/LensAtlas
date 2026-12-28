"""US11703669B2/example-9: zoom lens, 14 elements, 4.72 to 141.72 mm, f/2.06 to 4.64. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d22, d24, d27, d29
    1: (4.72, 2.06, 34.9, 0.55, 37.44, 13.1, 9.16, 4.53, 1.003025),
    2: (38.09, 4.06, None, 29.85, 8.15, 1.98, 10.87, 13.93, 0.996201),
    3: (141.72, 4.64, None, 37.17, 0.82, 0.49, 22.61, 3.69, 1.028712),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (42.7341, -5.96989e-06, -4.15753e-07, -3.30553e-09, 0.0, 0.0, 0.0, -7.36108e-17),
    19: (0.0998217, -9.80035e-05, -4.79424e-07, -4.17413e-09, 0.0, 0.0, 0.0, -1.11387e-15),
    20: (35.0628, 4.72596e-05, 2.30156e-07, 1.61937e-09, 0.0, 0.0, 0.0, -8.86808e-16),
    25: (6.94502, -1.14919e-04, -1.20721e-06, -5.42754e-08, 0.0, 0.0, 0.0, -2.10388e-14),
}  # fmt: skip


def rows(d11, d17, d22, d24, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (178.151, 1.76, (1.96752, 31.2)),  # 1
        (54.619, 7.14, (1.47736, 80.9)),
        (-223.893, 0.17, None),
        (59.107, 1.27, (1.963, 18.2)),
        (70.632, 0.17, None),  # 5
        (56.397, 3.79, (1.56395, 72.1)),
        (575.677, 0.17, None),
        (32.329, 1.01, (1.86095, 28.1)),
        (28.136, 0.17, None),
        (28.424, 4.98, (1.43421, 95.1)),  # 10
        (108.699, d11, None),
        (58.429, 0.52, (1.95375, 32.3)),
        (7.49, 4.93, None),
        (-12.352, 0.69, (1.69666, 55.5)),
        (28.192, 0.17, None),  # 15
        (20.971, 2.42, (1.95443, 17.9)),
        (-60.028, d17, None),
        (INF, 1.32, None),  # 18: stop
        (10.539, 3.24, (1.53775, 74.7)),
        (-52.941, 1.69, None),  # 20
        (22.809, 1.62, (1.89004, 31.7)),
        (9.613, d22, None),
        (20.243, 3.66, (1.59515, 67.4)),
        (-172.843, d24, None),
        (17.87, 4.51, (1.55332, 71.7)),  # 25
        (-8.248, 4.52, (1.7282, 36.2)),
        (-26.364, d27, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11703669B2/example-9")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
