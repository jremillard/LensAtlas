"""US8941925B2/table-1: zoom lens, 13 elements, 4.55 to 134.21 mm, f/3.5 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d25, d27
    1: (4.55, 3.5, 40.5, 0.5, 20.406, 3.42, 2.632, 3.0, 1.129086),
    2: (24.71, 5.4, 9.0, 18.747, 7.298, 4.868, 4.525, 10.294, 1.127736),
    3: (134.21, 6.3, 1.7, 31.17, 0.6, 2.22, 17.349, 5.951, 1.13047),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.392e-04, -3.614e-06, 7.695e-09, 0.0),
    7: (0.0, 2.671e-04, 6.951e-06, 4.191e-07, 0.0),
    15: (-1.0, -1.01e-04, -7.181e-06, -7.905e-08, -9.87e-08),
    16: (0.0, -7.388e-05, -2.511e-06, -2.285e-06, 0.0),
    22: (0.0, 3.893e-04, 1.268e-04, -1.232e-05, 4.136e-07),
    23: (0.0, 4.992e-04, 7.303e-05, -4.028e-06, 0.0),
    24: (0.0, -3.981e-04, -9.094e-06, -2.257e-07, -1.793e-08),
    25: (0.0, -5.597e-04, -8.508e-06, -5.52e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (54.191, 1.1, (1.834, 37.3)),  # 1
        (25.314, 4.36, (1.437, 95.1)),
        (-201.636, 0.1, None),
        (24.998, 3.15, (1.59282, 68.6)),
        (221.867, d5, None),  # 5
        (-97.487, 0.7, (1.76802, 49.2)),
        (6.175, 2.52, None),
        (120.0, 1.11, (1.80518, 25.5)),
        (-37.78, 0.89, None),
        (-10.701, 0.6, (1.7725, 49.6)),  # 10
        (16.905, 0.05, None),
        (12.601, 1.66, (1.92286, 20.9)),
        (106.459, d13, None),
        (INF, 0.0, None),  # 14: stop
        (6.97, 3.1, (1.62041, 60.3)),  # 15
        (-15.974, 0.1, None),
        (23.731, 2.0, (1.59349, 67)),
        (-7.48, 0.5, (1.883, 40.8)),
        (5.742, 0.48, None),
        (7.585, 2.11, (1.48749, 70.4)),  # 20
        (-7.585, d21, None),
        (-14.589, 1.35, (1.4971, 81.6)),
        (24.41, d23, None),
        (13.5, 1.9, (1.54358, 55.7)),
        (71.516, d25, None),  # 25
        (INF, 0.8, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8941925B2/table-1")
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
