"""US10690896B2/example-1: zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.64 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d8, d10, d16, d19, d23
    1: (18.5, 3.64, 40.3, 33.51, 6.23, 2.96, 1.7, 9.07, 43.860582),
    2: (35.0, 4.62, None, 11.32, 7.18, 2.0, 5.67, 5.1, 59.944811),
    3: (53.4, 5.88, None, 3.41, 7.4, 1.78, 9.57, 1.2, 75.84182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.43618e-05, 3.23919e-08, -6.25295e-11, 2.95784e-13),
    21: (-1.0, 2.4315e-05, -6.35221e-09, 2.2476e-10, -3.95108e-12),
}  # fmt: skip


def rows(d6, d8, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (80.72, 2.0, (1.58913, 61.22)),  # 1
        (18.88, 0.17, (1.56093, 36.64)),
        (17.05, 9.35, None),
        (240.48, 1.4, (1.62299, 58.12)),
        (17.63, 5.0, (1.84666, 23.8)),  # 5
        (32.74, d6, None),
        (164.19, 1.65, (1.48749, 70.31)),
        (-48.23, d8, None),
        (-30.49, 0.8, (1.7725, 49.62)),
        (-87.64, d10, None),  # 10
        (46.43, 3.05, (1.48749, 70.31)),
        (-31.99, 0.1, None),
        (25.5, 4.2, (1.48749, 70.31)),
        (-25.5, 0.8, (1.84666, 23.8)),
        (-60.79, 0.75, None),  # 15
        (INF, d16, None),  # 16: stop
        (-43.88, 2.27, (1.7552, 27.57)),
        (-13.9, 0.8, (1.70154, 41.02)),
        (38.98, d19, None),
        (81.93, 1.3, (1.52444, 56.21)),  # 20
        (91.62, 1.6, None),
        (-179.92, 2.3, (1.5168, 63.88)),
        (-21.95, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10690896B2/example-1")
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
