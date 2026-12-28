"""US8243370B2/example-3: zoom lens, 7 elements, 6.11 to 23.4 mm, f/2.06 to 5.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.11, 2.06, 33.67, 18.41, 4.7, 3.28),
    2: (14.71, 3.71, 17.45, 5.03, 14.68, 3.16),
    3: (23.4, 5.35, 11.18, 1.5, 24.65, 3.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -3.5438e-05, 9.12293e-07, -3.38114e-09, -3.29861e-11),
    2: (-2.43576, 6.7638e-04, -8.69639e-06, 1.94875e-07, -1.9648e-09),
    7: (-0.289275, -1.05883e-04, -1.41065e-06, 0.0, 0.0),
    8: (2140.84, 1.23606e-05, -7.3791e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-10840.973, 1.3, (1.84954, 40.1)),  # 1
        (6.73, 2.55, None),
        (12.556, 2.05, (1.92286, 18.9)),
        (28.855, d4, None),
        (INF, 0.0, None),  # 5: stop
        (INF, 0.2, None),
        (7.319, 2.7, (1.76414, 49)),
        (377.634, 0.2, None),
        (8.272, 1.6, (1.883, 40.8)),
        (-168.841, 0.4, (2.00069, 25.5)),  # 10
        (4.735, 2.31, None),
        (21.643, 1.6, (1.883, 40.8)),
        (-1384.644, 0.6, None),
        (INF, d14, None),
        (20.294, 1.8, (1.60311, 60.6)),  # 15
        (-83.433, d16, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243370B2/example-3")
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
