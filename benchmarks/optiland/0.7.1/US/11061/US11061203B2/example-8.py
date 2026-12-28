"""US11061203B2/example-8: zoom lens, 11 elements, 12 to 39.6 mm, f/1.75 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.0, 1.75, 41.86, 48.96, 2.6, 1.58, 12.13),
    2: (24.12, 2.8, 24.02, 27.06, 8.48, 26.01, 3.72),
    3: (39.6, 4.1, 15.19, 5.16, 16.49, 25.52, 18.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -3.51294e-05, -7.19525e-08, -2.78685e-11, -2.8056e-12, 1.62205e-14),
    9: (0.0, -1.96741e-05, -5.25613e-08, 1.31302e-11, -1.85017e-12, 1.00084e-14),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (215.778, 2.0, (1.83481, 42.7)),  # 1
        (21.39, 11.45, None),
        (-48.017, 1.5, (1.48749, 70.2)),
        (85.153, 2.0, None),
        (52.905, 2.86, (1.89286, 20.4)),  # 5
        (176.248, d6, None),
        (INF, 1.57, None),  # 7: stop
        (71.848, 5.41, (1.58313, 59.4)),
        (-47.799, 2.21, None),
        (20.696, 7.52, (1.497, 81.5)),  # 10
        (-73.506, 1.4, None),
        (49.609, 0.9, (1.90366, 31.3)),
        (15.856, 2.3, None),
        (35.756, 3.12, (1.497, 81.5)),
        (-49.242, d15, None),  # 15
        (-50.319, 0.8, (1.497, 81.5)),
        (27.093, d17, None),
        (27.112, 4.26, (1.83481, 42.7)),
        (188.985, 1.2, (1.68893, 31.1)),
        (21.977, 2.16, None),  # 20
        (32.586, 4.93, (1.497, 81.5)),
        (-53.147, d22, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 4.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061203B2/example-8")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
