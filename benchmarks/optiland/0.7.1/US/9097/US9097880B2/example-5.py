"""US9097880B2/example-5: zoom lens, 9 elements, 18.2 to 52.1 mm, f/3.61 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d14, d18, d22
    1: (18.2, 3.61, 36.77, 23.01, 2.25, 10.36, 7.83, 0.504243),
    2: (35.22, 5.31, 21.11, 7.71, 0.85, 9.43, 19.32, 0.488713),
    3: (52.1, 7.0, 14.63, 3.28, -0.56, 8.98, 30.33, 0.481273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.50689e-06, 4.97218e-08, -4.36623e-10, 1.27517e-12),
    8: (0.0, 3.85936e-05, 2.90621e-07, 1.75936e-08, 0.0),
    14: (0.0, 3.14991e-04, 2.32339e-06, 1.57121e-07, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (209.292, 0.7, (1.883, 40.8)),  # 1
        (15.755, 0.27, None),
        (15.9, 1.74, (1.5311, 56)),
        (15.473, 2.93, None),
        (17.356, 2.6, (1.92286, 20.9)),  # 5
        (26.517, d6, None),
        (INF, d7, None),  # 7: stop
        (10.078, 3.0, (1.6935, 53.2)),
        (41.379, 0.49, None),
        (19.773, 2.6, (1.55332, 71.7)),  # 10
        (-20.609, 0.7, (1.76182, 26.5)),
        (31.011, 0.64, None),
        (-96.706, 0.9, (1.76802, 49.2)),
        (1103.906, d14, None),
        (901.149, 2.1, (1.80518, 25.4)),  # 15
        (-36.521, 2.36, None),
        (-14.4, 0.9, (1.804, 46.6)),
        (-38.55, d18, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097880B2/example-5")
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
