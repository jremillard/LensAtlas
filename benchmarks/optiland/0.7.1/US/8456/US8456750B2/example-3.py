"""US8456750B2/example-3: zoom lens, 6 elements, 4.066 to 17.5 mm, f/2.79 to 7.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.066, 2.79, 39.64, 10.884, 3.652, 1.851),
    2: (8.3, 4.13, 22.04, 4.102, 8.659, 1.753),
    3: (17.5, 7.08, 10.52, 0.677, 19.286, 1.545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.061e-03, -2.0028e-04, 2.7995e-05, -1.3397e-06),
    4: (0.0, -4.5663e-04, -1.3284e-04, 1.6381e-05, -1.0493e-06),
    5: (-0.755, -5.0707e-05, 2.0572e-05, 0.0, 0.0),
    6: (0.0, 6e-04, 0.0, 0.0, 0.0),
    13: (0.0, 2.0363e-04, -3.2867e-05, 1.3298e-06, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-43.2545, 0.7, (1.755, 52.3)),  # 1
        (4.325, 1.25, None),
        (15.0684, 1.75, (1.607, 27)),
        (-27.9154, d4, None),
        (4.0618, 1.55, (1.59201, 67.1)),  # 5
        (-17.7481, 0.0, None),
        (INF, 0.1, None),  # 7: stop
        (5.5891, 0.8, (1.632, 23)),
        (2.7855, 0.4, None),
        (4.5259, 1.0, (1.60311, 65.4)),  # 10
        (4.5779, d11, None),
        (14.0251, 1.55, (1.59201, 67.1)),
        (-34.1713, d13, None),
        (INF, 1.0, (1.5168, 63.9)),
        (INF, 0.71, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456750B2/example-3")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
