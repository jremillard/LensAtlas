"""US7589908B2/example-6: zoom lens, 11 elements, 3.7 to 60 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (3.7, 1.85, 35.09, 0.65, 20.33, 3.03, 4.65),
    2: (16.57, 2.7, 9.19, 13.31, 4.67, 2.68, 9.18),
    3: (60.0, 3.0, 2.56, 21.57, 0.71, 9.79, 1.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0138117, -1.66276e-04, 9.47481e-07, -9.38919e-08),
    13: (-6.38981, 1.94512e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (33.284, 1.1, (1.84666, 23.9)),  # 1
        (21.289, 4.6, (1.48749, 70.2)),
        (-2362.697, 0.15, None),
        (21.472, 2.6, (1.62299, 58.2)),
        (80.353, d5, None),  # 5
        (80.089, 0.7, (1.83481, 42.7)),
        (5.841, 2.9, None),
        (-35.147, 0.6, (1.6968, 55.5)),
        (10.825, 0.6, None),
        (9.712, 1.4, (1.94595, 18)),  # 10
        (23.307, d11, None),
        (8.079, 2.3, (1.48749, 70.2)),
        (-45.307, 1.3, None),
        (INF, 2.2, None),  # 14: stop
        (-73.979, 0.6, (1.80518, 25.4)),  # 15
        (10.851, 0.2, None),
        (18.493, 1.6, (1.7725, 49.6)),
        (-17.273, d18, None),
        (13.406, 1.75, (1.6968, 55.5)),
        (-31.321, 0.55, (1.84666, 23.9)),  # 20
        (-177.88, d21, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589908B2/example-6")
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
