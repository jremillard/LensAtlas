"""US12360349B2/example-4: zoom lens, 14 elements, 10.01 to 17.46 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d16, d22
    1: (10.01, 4.12, 62.23, 18.93, 3.46, 1.95),
    2: (13.27, 4.12, 56.44, 8.96, 3.42, 6.06),
    3: (17.46, 4.12, 51.1, 1.51, 2.08, 11.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.97191e-05, 2.99251e-08, -1.74633e-10, 3.51937e-13, -3.26372e-16, 1.26655e-19),
    2: (-2.4797, 2.99962e-05, -9.92794e-09, 8.4256e-10, -4.80444e-12, 1.10882e-14, -8.16079e-18),
    23: (0.0, -3.86203e-05, -2.01864e-07, 1.20212e-09, -1.3195e-11, 4.25469e-14, 0.0),
}  # fmt: skip


def rows(d10, d16, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (220.275, 2.9, (1.72916, 54.7)),  # 1
        (32.41, 6.15, None),
        (31.175, 1.4, (1.883, 40.8)),
        (16.115, 9.51, None),
        (-290.66, 1.3, (1.72916, 54.7)),  # 5
        (22.553, 3.91, None),
        (-169.571, 1.3, (1.497, 81.5)),
        (21.068, 0.2, None),
        (21.618, 6.82, (1.71491, 36.9)),
        (-85.58, d10, None),  # 10
        (INF, 1.19, None),  # 11: stop
        (17.641, 1.0, (1.98612, 16.5)),
        (13.039, 5.84, (1.54531, 64)),
        (-14.123, 1.0, (1.90043, 37.4)),
        (21.053, 4.1, (1.8081, 22.8)),  # 15
        (-23.652, d16, None),
        (16.079, 1.2, (2.0509, 26.9)),
        (11.931, 11.74, (1.497, 81.5)),
        (-84.81, 0.15, None),
        (30.614, 1.2, (1.95375, 32.3)),  # 20
        (11.826, 7.43, (1.43875, 94.7)),
        (-101.861, d22, None),
        (-37.104, 1.5, (1.883, 40.8)),
        (-79.002, 15.91, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12360349B2/example-4")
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
