"""US8264780B2/table-13: zoom lens, 11 elements, 4 to 38.4 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d22, d26
    1: (4.0, 3.5, 40.6, 0.4, 9.065, 2.4, 3.143, 0.595441),
    2: (14.2, 5.1, 12.2, 9.037, 3.985, 7.296, 4.109, 0.604287),
    3: (38.4, 5.6, 4.6, 15.37, 1.2, 10.081, 2.45, 0.613273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.745e-04, -6.09e-05, -7.531e-06, 7.326e-08),
    12: (0.0, -1.493e-03, 1.354e-05, -2.2e-05, 1.1e-06),
    14: (-1.0, -4.342e-04, 2.04e-04, 2.1e-05, 0.0),
    15: (0.0, 9.551e-04, 2.49e-04, 1.412e-05, 0.0),
    21: (0.0, 2.832e-03, -4.894e-04, 2.688e-05, 0.0),
    22: (0.0, 2.765e-03, -5.004e-04, 1.778e-05, 6.207e-07),
}  # fmt: skip


def rows(d6, d12, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (23.156, 0.75, (2.00069, 25.5)),  # 1
        (16.621, 0.259, None),
        (18.132, 2.187, (1.497, 81.6)),
        (459.802, 0.08, None),
        (20.88, 1.884, (1.59282, 68.6)),  # 5
        (INF, d6, None),
        (INF, 0.6, (1.883, 40.8)),
        (3.944, 1.339, None),
        (19.49, 0.5, (1.7725, 49.6)),
        (5.523, 0.1, None),  # 10
        (5.011, 1.1, (2.00178, 19.3)),
        (10.672, d12, None),
        (INF, 0.6, None),  # 13: stop
        (4.072, 1.1, (1.58313, 59.5)),
        (-13.582, 0.1, None),  # 15
        (7.999, 1.1, (1.48749, 70.4)),
        (-7.999, 0.5, (1.84666, 23.8)),
        (-14.23, 0.1, None),
        (7.466, 0.5, (1.90366, 31.3)),
        (2.771, d20, None),  # 20
        (12.391, 1.2, (1.54358, 55.7)),
        (-54.696, d22, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.51, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8264780B2/table-13")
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
