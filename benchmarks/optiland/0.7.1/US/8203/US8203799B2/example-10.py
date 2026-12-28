"""US8203799B2/example-10: zoom lens, 10 elements, 5.1 to 47.878 mm, f/2.97 to 5.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d16, d18
    1: (5.10035, 2.9728, 40.8, 0.2478, 10.66256, 4.85984, 2.8),
    2: (14.61391, 3.9051, 14.6, 6.93566, 3.7426, 5.00342, 7.17758),
    3: (47.8779, 5.97, 4.6, 13.13911, 0.7, 19.0144, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.3697e-05, 1.2645e-07, -3.5001e-09, 2.7456e-11),
    6: (0.0, -1.7319e-04, -5.0357e-05, 1.5493e-06, -4.0112e-08),
    7: (0.0, -1.4346e-03, -1.0891e-04, 7.1179e-06, 0.0),
    8: (0.0, -6.3685e-04, -2.6576e-05, 5.5023e-07, 7.3715e-08),
    12: (-0.088, -8.4687e-04, 1.0696e-05, -9.726e-06, 1.6721e-06),
    13: (-15.2988, 1.702e-05, 2.8245e-05, -8.9484e-06, 2.0472e-06),
    17: (0.0, -1.4669e-04, 1.6635e-05, -3.7257e-07, 3.3527e-09),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (15.7795, 0.8, (1.94595, 17.98)),  # 1
        (12.8835, 3.2, (1.62263, 58.16)),
        (-585.5536, d3, None),
        (45.4526, 0.7, (2.0033, 28.27)),
        (5.1171, 2.2, None),  # 5
        (-21.0369, 0.7, (1.53071, 55.69)),
        (6.4036, 0.7, (1.7629, 15.8)),
        (14.2269, 0.1, None),
        (10.4388, 1.1, (1.94595, 17.98)),
        (17.2045, d10, None),  # 10
        (INF, -0.3, None),  # 11: stop
        (4.769, 1.6, (1.58313, 59.38)),
        (-13.462, 0.1, None),
        (4.5093, 1.25, (1.6968, 55.53)),
        (12.8902, 0.3, (2.00069, 25.46)),  # 15
        (3.1309, d16, None),
        (9.8739, 1.8284, (1.53071, 55.69)),
        (5201.2141, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.05089, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-10")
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
