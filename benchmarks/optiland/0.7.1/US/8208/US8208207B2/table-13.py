"""US8208207B2/table-13: zoom lens, 6 elements, 4.17 to 20.225 mm, f/3.6 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.17, 3.6, 50.7, 14.268, 2.111, 1.65),
    2: (11.0, 6.104, 20.2, 3.665, 3.687, 5.812),
    3: (20.225, 5.95, 11.7, 1.081, 11.533, 8.912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.287e-03, -2.604e-05, -9.489e-08, 2.626e-09),
    2: (0.0, -3.539e-04, 7.47e-06, 6.516e-06, -3.895e-07),
    3: (0.0, -2.042e-03, -9.88e-05, 7e-06, -1.005e-07),
    4: (0.0, -1.6e-03, -1.173e-04, 8.707e-06, -1.599e-07),
    6: (0.0, 3.148e-04, 1.175e-04, 0.0, 0.0),
    7: (0.0, 2.336e-03, 2.121e-04, -2.756e-05, 0.0),
    10: (0.0, 3.1e-03, -3.532e-04, -1.472e-04, 0.0),
    11: (0.0, 7.141e-03, -2.59e-05, -9.649e-05, 0.0),
    12: (0.0, -3.301e-05, -3.063e-06, 1.229e-07, 0.0),
    13: (0.0, -1.472e-04, -4.845e-06, 2.396e-07, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (175.353, 0.55, (1.85135, 40.1)),  # 1
        (4.865, 1.677, None),
        (6.482, 1.342, (2.00178, 19.3)),
        (9.735, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.148, 1.783, (1.61881, 63.8)),
        (-48.578, 0.1, None),
        (7.329, 1.511, (1.497, 81.6)),
        (20.199, 0.243, None),
        (-29.483, 1.356, (1.84666, 23.8)),  # 10
        (6.131, d11, None),
        (10.034, 1.511, (1.54358, 55.7)),
        (32.048, d13, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.586891, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208207B2/table-13")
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
