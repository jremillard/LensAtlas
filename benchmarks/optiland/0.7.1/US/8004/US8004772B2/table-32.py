"""US8004772B2/table-32: zoom lens, 6 elements, 4.514 to 21.063 mm, f/2.92 to 6.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.5138, 2.92234, 42.966, 14.3758, 2.4307, 3.9617, 0.896327),
    2: (11.0107, 4.74573, None, 4.2462, 11.1258, 2.133, 0.863446),
    3: (21.063, 6.11588, None, 0.2, 20.7413, 1.8547, 0.871631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.27932e-07, -4.95347e-08, 0.0, 0.0, 0.0, 0.0),
    2: (-1.15549, 9.45387e-04, 1.00448e-05, -3.40038e-06, 2.83776e-07, -9.69584e-09, 1.1752e-10),
    3: (0.0, 2.60379e-04, 6.6778e-06, -2.20806e-06, 1.70845e-07, -5.50808e-09, 6.38203e-11),
    5: (-0.233677, -3.3727e-04, 5.87427e-06, -3.18469e-06, 2.159e-07, 0.0, 0.0),
    12: (0.0, -3.84815e-04, 1.89763e-05, -9.66009e-07, 2.07197e-07, -2.90921e-09, 0.0),
    13: (0.0, -8.25767e-05, -1.37702e-05, 1.8248e-06, 5.4951e-08, 2.05096e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (48.2, 1.06, (1.8528, 39)),  # 1
        (5.406, 1.504, None),
        (8.597, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.378, 2.5, (1.80359, 40.8)),  # 5
        (-74.886, 0.0, None),
        (-74.886, 0.4, (1.80518, 25.5)),
        (3.798, 0.477, None),
        (12.732, 1.144, (1.7725, 49.6)),
        (-16.773, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (147.88, 1.334, (1.60602, 57.4)),
        (-13.664, d13, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-32")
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
