"""US9097880B2/example-3: zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16, d20
    1: (18.2, 3.61, 36.77, 23.2, 7.94, 7.51, 0.49279),
    2: (35.31, 5.31, 21.07, 6.4, 7.6, 17.37, 0.523851),
    3: (52.1, 7.0, 14.63, 0.7, 7.29, 27.21, 0.524755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.85663e-06, -6.42586e-09, -1.34037e-11, -2.33517e-13),
    5: (0.0, -6.78016e-05, -2.39198e-06, 9.66286e-09, -2.78029e-09),
    6: (0.0, 6.44369e-07, -2.42536e-06, -1.35785e-07, 0.0),
    11: (0.0, 1.37313e-04, 2.61315e-06, 9.51658e-08, 0.0),
    16: (0.0, -2.87189e-05, 1.45191e-08, -1.30367e-09, 4.1317e-12),
}  # fmt: skip


def rows(d4, d12, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-941.504, 2.1, (1.85135, 40.1)),  # 1
        (16.681, 2.96, None),
        (19.114, 2.9, (1.92286, 20.9)),
        (32.192, d4, None),
        (10.682, 3.6, (1.58313, 59.4)),  # 5
        (-358.259, 0.36, None),
        (25.252, 1.6, (1.48749, 70.2)),
        (129.775, 1.2, (1.80809, 22.8)),
        (16.42, 1.18, None),
        (-55.945, 1.5, (1.55332, 71.7)),  # 10
        (-15.97, 0.99, None),
        (INF, d12, None),  # 12: stop
        (-22.687, 1.8, (1.80518, 25.4)),
        (-13.868, 1.75, None),
        (-10.179, 1.2, (1.76802, 49.2)),  # 15
        (-35.476, d16, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097880B2/example-3")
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
