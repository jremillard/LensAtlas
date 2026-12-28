"""US9261681B2/example-1: zoom lens, 8 elements, 3.31 to 18.8 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.31, 2.88, 44.91, 16.15, 0.62, 1.5, 3.89),
    2: (11.16, 4.48, 19.14, 1.98, 8.44, 3.48, 3.88),
    3: (18.8, 6.08, 11.65, 0.58, 6.39, 16.52, 2.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (151338.0, -1.33516e-04, 3.51307e-06, -5.01105e-08, 2.20144e-10),
    2: (-1.72475, 9.94393e-04, -1.46006e-05, 3.45252e-07, -6.58326e-09),
    6: (-0.255243, -2.33933e-04, -1.78897e-05, 1.09226e-06, -2.27316e-07),
    7: (18225.9, 4.90919e-04, -1.22588e-05, 2.72619e-07, -2.89005e-07),
    12: (0.131694, -6.89502e-05, -3.6168e-05, 7.53195e-07, 1.75191e-07),
    17: (6.83058, 6.15048e-04, -3.47958e-05, 1.53231e-06, -2.54684e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-2940.699, 0.7, (1.85135, 40.1)),  # 1
        (4.543, 2.54, None),
        (10.119, 1.43, (2.14352, 17.8)),
        (18.277, d4, None),
        (INF, -0.3, None),  # 5
        (6.746, 1.77, (1.83441, 37.3)),
        (-557.913, 0.2, None),
        (7.155, 0.89, (1.497, 81.5)),
        (24.219, 0.4, (1.92286, 20.9)),
        (4.892, 0.99, None),  # 10
        (-30.288, 1.02, (1.55332, 71.7)),
        (-5.89, 0.5, None),
        (INF, d13, None),  # 13: stop
        (23.136, 0.7, (1.48749, 70.2)),
        (11.048, d15, None),  # 15
        (19.158, 1.68, (1.58313, 59.4)),
        (-22.2, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.3, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9261681B2/example-1")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
