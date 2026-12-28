"""US9952446B2/example-8: zoom lens, 11 elements, 17.26 to 86.34 mm, f/1.85 to 2.47. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d19, d21
    1: (17.26, 1.85, 9.86, 2.14, 15.45, 6.54, 7.0),
    2: (48.58, 2.03, 3.53, 12.28, 5.31, 4.18, 9.36),
    3: (86.34, 2.47, 1.99, 16.63, 0.96, 7.89, 5.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.572217, 5.33522e-05, 2.24784e-07, -1.30744e-08),
    14: (0.0, 1.34763e-04, -1.93585e-06, 0.0),
}  # fmt: skip


def rows(d7, d12, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (60.785, 4.35, (1.48749, 70.2)),  # 1
        (-233.42, 0.15, None),
        (26.269, 6.28, (1.497, 81.5)),
        (166.295, 6.34, None),
        (27.129, 5.83, (1.48749, 70.2)),  # 5
        (-128.561, 1.2, (1.90366, 31.3)),
        (24.54, d7, None),
        (32.816, 0.7, (2.001, 29.1)),
        (9.886, 2.71, None),
        (-9.293, 0.7, (1.6968, 55.5)),  # 10
        (22.115, 1.43, (1.95906, 17.5)),
        (-53.299, d12, None),
        (9.359, 3.9, (1.6935, 53.2)),
        (-36.781, 1.18, None),
        (INF, 2.2, None),  # 15: stop
        (-16.465, 0.6, (1.85478, 24.8)),
        (9.121, 0.34, None),
        (12.877, 2.67, (1.48749, 70.2)),
        (-14.437, d19, None),
        (16.996, 2.04, (1.91082, 35.3)),  # 20
        (-105.99, d21, None),
        (INF, 2.34, (1.51633, 64.1)),
        (INF, 4.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9952446B2/example-8")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
