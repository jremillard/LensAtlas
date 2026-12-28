"""US8456750B2/example-4: zoom lens, 5 elements, 4.066 to 16.424 mm, f/3.04 to 6.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (4.066, 3.04, 40.01, 10.427, 3.343, 2.589),
    2: (8.172, 4.33, 22.17, 3.733, 7.784, 2.667),
    3: (16.424, 6.91, 11.19, 0.402, 16.859, 2.826),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.0878e-03, 1.1513e-05, -4.1891e-06, 5.2157e-08),
    6: (0.344, -2.6647e-03, -1.0021e-04, -1.6362e-05, 1e-15),
    7: (-10.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.506, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 4.3501e-04, -5.2703e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-50.0, 0.7, (1.741, 52.7)),  # 1
        (4.4218, 1.35, None),
        (12.9385, 1.6, (1.632, 23)),
        (-89.3093, d4, None),
        (INF, 0.0, None),  # 5: stop
        (3.8098, 1.6, (1.59252, 67.9)),
        (-10.9002, 0.1, None),
        (9.2735, 1.2, (1.632, 23)),
        (3.1427, d9, None),
        (-109.329, 1.55, (1.5311, 56)),  # 10
        (-8.8801, d11, None),
        (INF, 0.8, (1.5168, 63.9)),
        (INF, 0.84, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456750B2/example-4")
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
