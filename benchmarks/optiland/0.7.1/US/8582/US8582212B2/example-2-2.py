"""US8582212B2/example-2-2: zoom lens, 11 elements, 14.28 to 41.159 mm, f/3.57 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.28, 3.57, 40.81, 31.652, 3.576, 3.08),
    2: (24.22, 4.59, None, 16.183, 2.148, 19.978),
    3: (41.159, 5.78, None, 1.06, 9.91, 27.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 5.9559e-05, -1.3717e-07, 4.9357e-10, 0.0),
    4: (-3.7825, 1.0523e-04, -4.1784e-07, 1.2064e-09, -2.9471e-12),
    15: (-1.7648, 2.9298e-05, -4.1055e-08, 2.0913e-09, -1.4188e-11),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (1152.787, 1.8, (1.7725, 49.6)),  # 1
        (16.501, 2.116, None),
        (32.509, 2.0, (1.52542, 55.78)),
        (15.856, 6.883, None),
        (28.166, 2.73, (1.84666, 23.78)),  # 5
        (62.914, d6, None),
        (40.635, 2.31, (1.883, 40.76)),
        (-125.587, 4.748, None),
        (INF, 0.53, None),  # 9: stop
        (13.681, 3.395, (1.497, 81.54)),  # 10
        (-49.367, 1.035, (1.91082, 35.25)),
        (19.152, 6.447, None),
        (24.97, 2.013, (1.58267, 46.42)),
        (11.093, 5.178, (1.497, 81.54)),
        (-24.504, d15, None),  # 15
        (-19.566, 2.012, (1.8081, 22.76)),
        (-14.844, 2.843, None),
        (-14.665, 1.0, (1.834, 37.16)),
        (-42.193, d19, None),
        (119.278, 2.297, (1.7859, 44.2)),  # 20
        (-141.669, 11.3, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8582212B2/example-2-2")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
