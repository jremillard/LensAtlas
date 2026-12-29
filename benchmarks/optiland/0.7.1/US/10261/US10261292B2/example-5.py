"""US10261292B2/example-5: zoom lens, 19 elements, 51.6 to 120 mm, f/4.5 to 5.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d18, d33
    1: (51.6, 4.5, 15.95, 3.13, 34.86, 38.578826),
    2: (75.0, 4.95, None, 11.86, 19.77, 44.950323),
    3: (120.0, 5.68, 6.885, 20.49, 0.98, 55.137838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 4.66545e-06, 2.95477e-10, -1.58425e-12, 3.14972e-16),
    6: (-1.0, -6.8586e-07, -9.09798e-10, -7.61112e-12, 1.75584e-14),
    9: (-1.0, -9.29035e-07, -1.42403e-10, 3.682e-12, -6.17569e-15),
}  # fmt: skip


def rows(d13, d18, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (58.37, 1.77, (1.58913, 61.22)),  # 1
        (25.55, 0.14, (1.56093, 36.64)),
        (22.64, 10.45, None),
        (33.65, 4.2, (1.78472, 25.64)),
        (108.02, 5.95, None),  # 5
        (-72.08, 0.14, (1.56093, 36.64)),
        (-71.27, 1.26, (1.801, 34.92)),
        (110.38, 2.3, None),
        (44.75, 4.9, (1.62299, 58.12)),
        (-86.43, 0.07, None),  # 10
        (68.16, 1.29, (1.79504, 28.69)),
        (22.79, 5.25, (1.56883, 56)),
        (-263.29, d13, None),
        (-113.39, 1.01, (1.6968, 55.52)),
        (33.66, 3.15, (1.80809, 22.74)),  # 15
        (86.78, 1.26, None),
        (-92.18, 1.01, (1.59319, 67.9)),
        (88.17, d18, None),
        (INF, 1.05, None),  # 19: stop
        (32.69, 2.8, (1.49782, 82.57)),  # 20
        (-76.88, 0.07, None),
        (34.97, 3.5, (1.49782, 82.57)),
        (-47.1, 0.99, (1.902, 25.26)),
        (171.3, 12.37, None),
        (45.45, 3.15, (1.902, 25.26)),  # 25
        (-29.37, 1.05, (1.741, 52.77)),
        (75.5, 2.46, None),
        (-142.87, 1.05, (2.00069, 25.46)),
        (28.85, 2.52, None),
        (41.95, 3.15, (1.85026, 32.35)),  # 30
        (-51.42, 5.44, None),
        (-19.72, 0.99, (1.79504, 28.69)),
        (-41.86, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10261292B2/example-5")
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
