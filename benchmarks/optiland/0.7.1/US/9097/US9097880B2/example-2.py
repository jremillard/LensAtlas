"""US9097880B2/example-2: zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d13, d15, d17, d21
    1: (18.2, 3.61, 36.77, 21.61, -0.16, 9.92, 2.0, 7.91, 0.493464),
    2: (35.24, 5.29, 21.1, 7.08, -0.69, 10.96, 2.0, 17.27, 0.497598),
    3: (52.1, 7.0, 14.63, 2.66, -1.21, 11.07, 1.95, 27.62, 0.485321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.489598, 2.05544e-05, 8.29112e-08, 1.9655e-10, 1.815e-14),
    6: (-0.681908, 1.00935e-04, 1.41205e-06, -6.67307e-09, 5.14516e-10),
    13: (0.0, 2.4889e-04, 1.5284e-06, 8.21576e-08, 0.0),
    17: (0.0, -1.29737e-05, -9.39646e-09, -7.15201e-10, 8.18626e-12),
}  # fmt: skip


def rows(d4, d5, d13, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (335.246, 2.0, (1.85135, 40.1)),  # 1
        (13.76, 3.21, None),
        (17.153, 2.7, (1.92286, 20.9)),
        (28.292, d4, None),
        (INF, d5, None),  # 5: stop
        (10.457, 3.5, (1.58313, 59.4)),
        (40.325, 0.36, None),
        (19.255, 1.8, (1.60311, 60.6)),
        (228.119, 0.93, None),
        (-19.704, 1.1, (1.84666, 23.8)),  # 10
        (201.902, 0.89, None),
        (127.08, 1.7, (1.55332, 71.7)),
        (-24.283, d13, None),
        (-235.335, 1.8, (1.80518, 25.4)),
        (-32.191, d15, None),  # 15
        (-13.421, 1.2, (1.76802, 49.2)),
        (-54.777, d17, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097880B2/example-2")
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
