"""US8514495B2/table-1: zoom lens, 6 elements, 3.61 to 10.27 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (3.61, 3.5, 36.8, 7.413, 2.001, 1.973, 1.030241),
    2: (5.21, 4.3, 25.4, 4.689, 4.689, 2.009, 1.030353),
    3: (10.27, 6.0, 12.8, 0.297, 1.139, 9.951, 1.030459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.819e-03, 2.222e-04, -1.626e-05, 4.628e-06),
    4: (0.0, -7.711e-04, -1.197e-04, 8.581e-05, -1.169e-05),
    6: (0.0, -2.333e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.971e-03, 0.0, 0.0, 0.0),
    10: (0.0, -1.211e-03, -1.135e-04, 3.216e-05, 0.0),
    11: (0.0, -1.423e-03, -7.063e-05, 2.382e-05, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-144.433, 0.5, (1.6968, 55.5)),  # 1
        (3.085, 0.928, None),
        (7.992, 4.226, (1.63548, 23.9)),
        (42.998, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.01, 1.438, (1.59201, 67)),
        (-7.647, 0.4, None),
        (9.822, 0.688, (1.60641, 27.2)),
        (3.194, d9, None),
        (INF, 0.986, (1.54358, 55.7)),  # 10
        (-12.9, d11, None),
        (19.458, 4.423, (1.60641, 27.2)),
        (15.0, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514495B2/table-1")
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
