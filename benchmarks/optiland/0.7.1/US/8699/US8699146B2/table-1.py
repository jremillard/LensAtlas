"""US8699146B2/table-1: zoom lens, 8 elements, 4.68 to 46.76 mm, f/3.2 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d15, d17, d21
    1: (4.68, 3.2, 42.3, 0.45, 12.921, 3.1, 5.071, 0.594709),
    2: (16.0, 4.6, 13.6, 12.008, 3.482, 4.607, 9.84, 0.59813),
    3: (46.76, 6.0, 4.8, 23.205, 0.305, 15.856, 5.072, 0.61525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.522e-04, -1.515e-05, 7.945e-07, -9.8e-08),
    10: (0.0, -5.491e-04, 1.842e-05, -2.464e-06, 0.0),
    12: (-1.0, -3.178e-04, 9.672e-05, -3.627e-05, 0.0),
    13: (0.0, -1.225e-04, -4.261e-04, 1.945e-05, 0.0),
    14: (0.0, 8.374e-05, -9.096e-04, 1.042e-04, 0.0),
    15: (0.0, 1.321e-03, -7.138e-04, 1.304e-04, 0.0),
    16: (0.0, -6.743e-05, -8.734e-05, 4.743e-06, -9.597e-08),
    17: (0.0, -7.972e-05, -9.46e-05, 4.587e-06, -8.287e-08),
}  # fmt: skip


def rows(d4, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (21.944, 0.9, (1.84666, 23.8)),  # 1
        (16.417, 0.32, None),
        (17.549, 2.847, (1.618, 63.4)),
        (-539.84, d4, None),
        (138.111, 0.6, (1.883, 40.8)),  # 5
        (5.256, 1.94, None),
        (67.086, 0.5, (1.59201, 67)),
        (6.616, 0.05, None),
        (6.144, 2.299, (1.6355, 23.6)),
        (47.063, d10, None),  # 10
        (INF, 0.6, None),  # 11: stop
        (4.296, 2.5, (1.497, 81.6)),
        (-9.307, 0.1, None),
        (9.15, 1.0, (1.60641, 27.2)),
        (3.751, d15, None),  # 15
        (17.0, 1.45, (1.54358, 55.7)),
        (77.613, d17, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8699146B2/table-1")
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
