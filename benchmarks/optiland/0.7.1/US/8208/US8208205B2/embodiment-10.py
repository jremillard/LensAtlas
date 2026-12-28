"""US8208205B2/embodiment-10: zoom lens, 5 elements, 6.68 to 18.94 mm, f/3.45 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.68, 3.45, 30.12, 13.5, 11.1, 0.979336),
    2: (12.81, 4.6, 16.83, 3.74, 15.94, 0.979919),
    3: (18.94, 5.76, 11.56, 0.3, 20.79, 0.961877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.28936, -2.75567e-05, 1.10586e-05, -7.89985e-07, 1.97858e-08),
    5: (0.0, -1.21065e-03, -2.98919e-05, -2.4814e-05, 1.37032e-06),
    6: (0.0, -1.94032e-03, -1.16006e-04, 0.0, 0.0),
    10: (0.0, 2.05376e-03, 9.54232e-05, -2.57044e-08, -8.48801e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (-19.556, 1.0, (1.864, 40.6)),  # 1
        (8.264, 1.76, None),
        (15.902, 1.5, (1.84666, 23.8)),
        (-180.043, d4, None),
        (5.605, 2.0, (1.55332, 71.7)),  # 5: stop
        (-8.013, 0.38, None),
        (-3.938, 0.8, (1.48749, 70.2)),
        (-4.36, 0.1, None),
        (23.118, 0.5, (1.80486, 24.7)),
        (7.603, d10, None),  # 10
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-10")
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
