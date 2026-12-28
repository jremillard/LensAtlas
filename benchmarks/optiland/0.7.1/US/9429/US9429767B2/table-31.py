"""US9429767B2/table-31: zoom lens, 8 elements, 3.88 to 14.94 mm, f/2.75 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d22
    1: (3.88, 2.75, 37.37, 12.233, 1.586, 1.059, 0.368241),
    2: (8.6, 4.55, 17.62, 4.867, 0.879, 9.133, 0.363345),
    3: (14.94, 6.2, 10.17, 0.202, 4.192, 10.484, 0.358637),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.07472e-04, 3.16503e-05, -4.30001e-07),
    2: (0.0, -1.26881e-03, 3.27667e-05, 4.26085e-07),
    8: (0.0, -8.38272e-04, -1.24613e-05, 9.62395e-07),
    9: (0.0, 6.00926e-04, 2.94584e-06, 1.56968e-06),
    17: (0.0, 3.79177e-04, -5.85431e-05, -7.33881e-06),
    18: (0.0, 3.74928e-03, -1.50964e-04, -2.33233e-06),
}  # fmt: skip


def rows(d6, d14, d16, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-11.305, 0.501, (1.61881, 63.9)),  # 1
        (6.544, 1.138, None),
        (INF, 5.899, (1.83481, 42.7)),
        (INF, 0.3, None),
        (23.36, 1.052, (1.94594, 18)),  # 5
        (59.916, d6, None),
        (INF, 0.0, None),  # 7: stop
        (4.916, 1.543, (1.497, 81.6)),
        (-10.983, 0.157, None),
        (7.179, 1.519, (1.618, 63.4)),  # 10
        (-17.067, 1.041, (1.883, 40.8)),
        (3.74, 0.478, None),
        (5.201, 1.169, (1.497, 81.6)),
        (1693.892, d14, None),
        (-226.424, 0.548, (1.435, 95)),  # 15
        (6.961, d16, None),
        (-42.365, 1.449, (1.52538, 56.3)),
        (-5.144, 0.3, None),
        (INF, 3.9, (1.5168, 64.2)),
        (INF, 0.1, None),  # 20
        (INF, 0.21, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9429767B2/table-31")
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
