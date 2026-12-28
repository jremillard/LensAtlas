"""US8208207B2/table-7: zoom lens, 6 elements, 4.17 to 20.329 mm, f/3.6 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.17, 3.6, 49.6, 13.72, 2.885, 1.975),
    2: (10.0, 5.509, 22.3, 4.171, 7.333, 3.29),
    3: (20.329, 5.95, 11.3, 1.52, 18.93, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.182e-05, 3.958e-05, -1.687e-06, 2.026e-08),
    2: (0.0, -1.613e-03, 4.409e-05, 6.701e-06, -4.133e-07),
    3: (0.0, -1.543e-03, -7.977e-05, 8.537e-06, -2.111e-07),
    4: (0.0, -1.167e-03, -9.982e-05, 9.934e-06, -2.712e-07),
    6: (0.0, -8.745e-04, -9.255e-05, 2.505e-06, 0.0),
    7: (0.0, -2.101e-04, 3.196e-05, 0.0, 0.0),
    8: (0.0, -1.403e-03, 1.742e-05, 5.717e-06, 0.0),
    11: (0.0, 5.228e-04, -5.419e-05, -1.733e-06, 0.0),
    12: (0.0, 1.016e-03, -9.574e-05, -1.942e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (67.936, 0.6, (1.85135, 40.1)),  # 1
        (4.707, 1.517, None),
        (6.671, 1.402, (2.00178, 19.3)),
        (10.441, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.927, 1.783, (1.61881, 63.8)),
        (-12.057, 0.1, None),
        (3.791, 1.051, (1.4971, 81.6)),
        (9.448, 0.6, (2.001, 29.1)),
        (2.919, d10, None),  # 10
        (41.467, 1.597, (1.54358, 55.7)),
        (-13.174, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.51, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, 0.589589, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208207B2/table-7")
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
