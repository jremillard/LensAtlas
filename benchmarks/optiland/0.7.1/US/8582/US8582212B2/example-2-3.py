"""US8582212B2/example-2-3: zoom lens, 12 elements, 14.296 to 41.145 mm, f/3.57 to 6.04. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d18, d21, d23
    1: (14.296, 3.57, 39.67, 29.347, 2.335, 5.628, 11.891),
    2: (24.207, 4.59, None, 15.018, 3.48, 20.215, 10.388),
    3: (41.145, 6.04, None, 1.0, 12.69, 23.83, 11.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.3907, -2.802e-05, -7.7372e-08, -1.2952e-10, -1.7021e-13),
    10: (-0.2056, 3.6941e-05, -1.6821e-07, 1.5142e-08, -1.0878e-10),
    17: (-2.5969, 3.5444e-05, -7.3076e-07, -3.4696e-08, 5.598e-11),
    18: (9.5853, 1.0126e-04, 6.378e-07, -3.3217e-08, 5.4691e-10),
    21: (0.0, 1.5275e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d21, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (309.077, 1.85, (1.7725, 49.6)),  # 1
        (21.837, 2.584, None),
        (42.35, 2.0, (1.58313, 59.38)),
        (13.369, 8.468, None),
        (30.605, 2.5, (1.84666, 23.78)),  # 5
        (68.19, d6, None),
        (42.054, 7.83, (1.883, 40.76)),
        (-102.912, 1.6, None),
        (INF, 0.9, None),  # 9: stop
        (15.08, 4.0, (1.497, 81.54)),  # 10
        (-31.434, 1.0, (1.91082, 35.25)),
        (29.998, 0.776, None),
        (28.025, 1.0, (1.5927, 35.31)),
        (12.35, 0.422, None),
        (9.844, 4.0, (1.51742, 52.43)),  # 15
        (12.489, 0.719, None),
        (15.003, 5.404, (1.497, 81.54)),
        (-87.323, d18, None),
        (210.946, 1.0, (1.834, 37.16)),
        (19.812, 0.8, (1.63387, 23.38)),  # 20
        (36.318, d21, None),
        (-303.237, 2.898, (1.7859, 44.2)),
        (-37.288, d23, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8582212B2/example-2-3")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
