"""US8004772B2/table-71: zoom lens, 7 elements, 4.846 to 26.963 mm, f/2.9 to 7.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.846, 2.90201, 39.6112, 11.44, 0.5529, 5.1398, 1.049224),
    2: (10.4141, 4.44683, None, 2.8111, 2.7579, 8.3769, 1.082204),
    3: (26.9631, 7.33626, None, 0.15, 28.0785, 0.296, 0.983436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.5359e-04, -5.06029e-06, 7.20897e-08, 0.0),
    2: (-1.59957, 1.57219e-03, 1.11451e-05, -8.91772e-07, 5.36076e-08),
    5: (-0.43378, 2.7311e-06, 5.63913e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (54.533, 1.35, (1.883, 40.8)),  # 1
        (4.961, 1.472, None),
        (6.673, 1.6, (1.92287, 18.9)),
        (10.192, d4, None),
        (4.208, 2.0, (1.78129, 58)),  # 5
        (9.608, 0.5, (1.64147, 23.9)),
        (3.585, 0.48, None),
        (7.931, 0.5, (1.75881, 27.4)),
        (4.136, 2.0, (1.60469, 40.7)),
        (-14.129, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (-154.557, 1.6, (1.60311, 60.6)),
        (-16.645, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-71")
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
