"""US9494775B2/example-2: zoom lens, 14 elements, 12.84 to 62.76 mm, f/2.06 to 4.02. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d21, d25, d27
    1: (12.84, 2.06, 35.53, 0.84, 26.9, 1.87, 1.79, 4.68, 2.7),
    2: (22.91, 3.5, 24.55, 6.97, 13.58, 1.75, 3.32, 4.9, 8.56),
    3: (62.76, 4.02, 10.16, 21.03, 1.02, 1.31, 11.72, 7.88, 14.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.466436, -1.27854e-05, 2.55056e-08, 0.0),
    12: (0.0, 1.21639e-05, 5.09743e-08, 0.0),
    17: (0.0, 1.58326e-05, 4.66063e-07, 3.17918e-09),
    18: (0.0, 5.86535e-05, 7.68295e-07, 1.04881e-08),
    24: (0.0, 3.80735e-05, 1.93897e-06, -1.27122e-08),
    25: (0.0, 1.25889e-05, 1.2602e-06, -9.71616e-09),
}  # fmt: skip


def rows(d3, d9, d16, d21, d25, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (44.365, 1.1, (1.92286, 18.9)),  # 1
        (34.315, 4.75, (1.7725, 49.6)),
        (457.662, d3, None),
        (1719.36, 0.75, (1.91082, 35.3)),
        (13.856, 6.56, None),  # 5
        (-29.218, 0.62, (1.713, 53.9)),
        (83.172, 0.06, None),
        (39.75, 2.39, (1.95906, 17.5)),
        (-171.518, d9, None),
        (INF, -0.1, None),  # 10
        (18.439, 3.47, (1.76802, 49.2)),
        (-339.588, 0.1, None),
        (11.794, 3.15, (1.48749, 70.2)),
        (25.029, 0.55, (2.00069, 25.5)),
        (12.538, 4.37, None),  # 15
        (INF, d16, None),  # 16: stop
        (25.318, 1.8, (1.6935, 53.2)),
        (-390.423, 1.14, None),
        (-17.856, 0.65, (1.80518, 25.4)),
        (-295.01, 3.05, (1.48749, 70.2)),  # 20
        (-15.006, d21, None),
        (1094.585, 2.66, (1.93111, 22.6)),
        (-44.649, 1.83, None),
        (-13.136, 0.7, (1.85135, 40.1)),
        (-27.51, d25, None),  # 25
        (40.0, 3.0, (1.52963, 47.2)),
        (200.0, d27, None),
        (INF, 1.03, (1.51633, 64.1)),
        (INF, 3.66, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9494775B2/example-2")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
