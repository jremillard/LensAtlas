"""US8004772B2/table-53: zoom lens, 6 elements, 4.986 to 23.141 mm, f/2.96 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.9861, 2.9552, 39.9116, 14.2276, 2.636, 4.4231, 0.410675),
    2: (11.0001, 4.87262, None, 5.5541, 11.7632, 2.0461, 0.342695),
    3: (23.1414, 6.08135, None, 0.2, 23.2131, 2.6861, 0.37638),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.10895, 9.8011e-04, 5.37935e-06, -3.31816e-06, 2.8255e-07, -9.79287e-09, 1.19194e-10),
    3: (0.0, 3.1662e-04, 4.52889e-06, -2.24766e-06, 1.71664e-07, -5.47562e-09, 6.19684e-11),
    5: (-0.223619, -3.15552e-04, 4.51483e-06, -3.56603e-06, 2.70787e-07, 0.0, 0.0),
    11: (0.0, -5.09159e-04, 3.02877e-06, -1.27336e-06, 1.46792e-07, -1.63257e-09, 0.0),
    12: (0.0, -5.90562e-04, -3.70497e-06, 3.88633e-07, 2.62396e-08, 1.43856e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (42.70102, 1.06, (1.8528, 39)),  # 1
        (5.57066, 1.504, None),
        (8.68434, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.39069, 2.5, (1.80359, 40.8)),  # 5
        (-70.26053, 0.4, (1.80518, 25.5)),
        (3.79211, 0.4769, None),
        (14.95528, 1.1441, (1.7725, 49.6)),
        (-16.77307, 0.3, None),
        (INF, d10, None),  # 10: stop
        (75.54035, 1.334, (1.68863, 52.8)),
        (-16.87201, d12, None),
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-53")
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
