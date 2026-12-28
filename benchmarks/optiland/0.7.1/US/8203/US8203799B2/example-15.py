"""US8203799B2/example-15: zoom lens, 15 elements, 5.117 to 24.947 mm, f/3.42 to 4.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d16, d19, d25, d27
    1: (5.11674, 3.4193, 40.5, 0.37543, 10.1445, 5.04206, 2.48587, 2.60168),
    2: (10.93691, 4.5117, 19.4, 4.83991, 5.68758, 2.03832, 6.88748, 1.20048),
    3: (24.94675, 4.9, 8.6, 10.13208, 0.38771, 0.95887, 8.19261, 0.9784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.72e-05, -2.1549e-07, 5.5177e-09, -8.4879e-11),
    6: (0.0, -1.907e-04, 1.3212e-06, 1.299e-08, 0.0),
    11: (11.1716, -2.4606e-03, 1.4463e-04, -5.0545e-06, 6.4239e-08),
    14: (-6.9788, -1.41e-03, 1.127e-04, -5.7367e-06, 1.0219e-07),
    20: (1.2365, -1.5144e-03, -4.4742e-05, 3.0444e-07, -3.7998e-07),
    23: (0.0, 1.0634e-03, -5.073e-05, 2.1658e-06, -2.9025e-07),
}  # fmt: skip


def rows(d8, d16, d19, d25, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-22.7309, 0.9, (2.14352, 17.77)),  # 1
        (621.5701, 0.3, None),
        (INF, 9.0, (1.90366, 31.32)),
        (INF, 0.2, None),
        (20.9932, 0.7, (1.62263, 58.16)),  # 5
        (20.9932, 0.1, (1.63387, 23.38)),
        (20.7303, 2.8, (2.043, 39)),
        (-30.2924, d8, None),
        (16.5838, 0.5, (1.883, 40.76)),
        (4.746, 2.2, None),  # 10
        (-48.023, 0.6, (1.53071, 55.69)),
        (11.4647, 0.5, (1.63387, 23.38)),
        (35.8884, 0.6, (1.53071, 55.69)),
        (7.6215, 0.5, None),
        (18.2837, 1.1, (1.84666, 23.78)),  # 15
        (-80.2498, d16, None),
        (10.3908, 1.1, (1.58313, 59.38)),
        (55.6108, 0.7, None),
        (INF, d19, None),  # 19: stop
        (6.1157, 2.3, (1.51633, 64.14)),  # 20
        (32.5083, 0.5, (1.92286, 20.88)),
        (14.8826, 2.0, (1.51633, 64.14)),
        (-8.2511, 2.0, None),
        (8.9582, 0.6, (1.92286, 20.88)),
        (3.3887, d25, None),  # 25
        (-21.9007, 2.0, (1.51633, 64.14)),
        (-6.5555, d27, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.38479, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-15")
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
