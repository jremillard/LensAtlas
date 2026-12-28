"""US8958007B2/example-3: zoom lens, 10 elements, 17.5 to 54 mm, f/3.47 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d19, d21
    1: (17.5, 3.47, 37.97, 38.74, 2.82, 0.82, 3.03, 36.59),
    2: (32.05, 4.38, 23.08, 13.3, 2.85, 0.79, 2.8, 51.53),
    3: (54.0, 5.8, 14.2, 1.1, 2.89, 0.75, 2.45, 73.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -4.33005e-05, -4.58352e-08, -2.40941e-09, 2.2483e-11),
}  # fmt: skip


def rows(d8, d10, d12, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (214.299, 3.3, (1.48749, 70.2)),  # 1
        (-415.242, 0.5, None),
        (41.824, 1.5, (1.713, 53.9)),
        (17.578, 7.6, None),
        (157.833, 1.2, (1.804, 46.6)),  # 5
        (22.506, 3.84, None),
        (23.6, 3.2, (1.78472, 25.7)),
        (46.417, d8, None),
        (56.673, 2.0, (1.51633, 64.1)),
        (-89.111, d10, None),  # 10
        (-31.019, 0.9, (1.7725, 49.6)),
        (268.018, d12, None),
        (24.791, 3.0, (1.62299, 58.2)),
        (-51.064, 1.04, None),
        (INF, 0.99, None),  # 15: stop
        (16.606, 2.5, (1.60311, 60.6)),
        (42.631, 2.78, None),
        (-85.541, 0.7, (1.738, 32.3)),
        (19.089, d19, None),
        (45.001, 2.5, (1.58313, 59.4)),  # 20
        (-35.174, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8958007B2/example-3")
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
