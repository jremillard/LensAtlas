"""US8004772B2/table-47: zoom lens, 7 elements, 4.823 to 23.869 mm, f/2.93 to 6.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d17
    1: (4.823, 2.92673, 41.2896, 15.5588, 2.636, 3.2715, 0.429663),
    2: (9.8989, 4.29935, None, 5.1363, 6.7258, 3.9858, 0.358665),
    3: (23.8686, 6.02423, None, 0.2, 20.8516, 2.6861, 0.388056),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.40989, 8.22545e-04, 7.45234e-06, -3.31504e-06, 2.82561e-07, -9.82067e-09, 1.18701e-10),
    3: (0.0, 1.68883e-04, 3.36e-06, -2.18923e-06, 1.71073e-07, -5.50897e-09, 6.19721e-11),
    5: (0.0, -9.17209e-04, -1.14922e-05, -3.86295e-07, -1.69119e-07, 3.29873e-08, -1.52387e-09),
    12: (0.0, 3.44434e-05, 2.52919e-05, -1.15251e-06, 1.31557e-07, -3.96388e-09, 0.0),
    13: (0.0, 5.44445e-04, -1.16407e-05, 1.60284e-06, 3.3308e-08, -2.54996e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (66.99756, 1.06, (1.8528, 39)),  # 1
        (5.92693, 1.504, None),
        (8.66891, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (6.04238, 1.473, (1.68863, 52.8)),  # 5
        (-31.84957, 0.1, None),
        (7.97831, 1.5226, (1.83481, 42.7)),
        (-7.42943, 0.01, (1.56732, 42.8)),
        (-7.42943, 0.4, (1.71736, 29.5)),
        (3.50287, 0.985, None),  # 10
        (INF, d11, None),  # 11: stop
        (-124.5368, 1.334, (1.68863, 52.8)),
        (-11.63546, d13, None),
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-47")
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
