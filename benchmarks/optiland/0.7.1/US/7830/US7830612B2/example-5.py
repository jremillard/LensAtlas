"""US7830612B2/example-5: zoom lens, 11 elements, 5.38 to 52.69 mm, f/2.88 to 4.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (5.38, 2.88, 35.6, 0.76, 18.5, 1.74, 3.72, 3.3),
    2: (19.88, 3.84, 10.96, 15.08, 3.93, 7.1, 5.11, 2.16),
    3: (52.69, 4.18, 4.18, 27.65, 1.09, 5.74, 8.54, 1.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.18045, -1.07674e-04, -9.59113e-07, 3.58907e-09, -1.4564e-10),
    13: (-8.29356, -8.00732e-05, 2.80192e-07, 7.05708e-09, -3.74408e-11),
    20: (0.725552, 1.34001e-04, -7.43617e-06, -1.34818e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (43.599, 1.27, (1.84666, 23.9)),  # 1
        (27.041, 3.88, (1.48749, 70.2)),
        (237.616, 0.24, None),
        (30.838, 2.85, (1.70731, 54.3)),
        (121.146, d5, None),  # 5
        (62.96, 0.97, (1.86845, 42.1)),
        (6.958, 3.29, None),
        (-29.264, 0.85, (1.81815, 46.1)),
        (16.475, 0.56, None),
        (13.256, 1.96, (1.92286, 18.9)),  # 10
        (73.933, d11, None),
        (14.924, 2.85, (1.58313, 59.4)),
        (-19.197, 2.39, None),
        (INF, 2.09, None),  # 14: stop
        (40.818, 0.97, (1.92271, 18.9)),  # 15
        (10.738, 0.27, None),
        (13.526, 2.19, (1.78736, 48.5)),
        (-16.033, d18, None),
        (-172.133, 0.85, (1.57129, 42.4)),
        (8.659, d20, None),  # 20
        (156.632, 2.18, (1.78084, 49)),
        (-13.062, d22, None),
        (INF, 0.8, (1.49, 70)),
        (INF, 3.32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830612B2/example-5")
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
