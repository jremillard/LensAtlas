"""US8102605B2/example-1: zoom lens, 11 elements, 5.31 to 25.47 mm, f/2.88 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22
    1: (5.31, 2.88, 41.22, 0.3, 15.98, 0.84, 7.83),
    2: (11.01, 3.8, 22.89, 5.25, 5.88, 2.76, 11.82),
    3: (25.47, 5.14, 10.34, 16.24, 2.79, 16.61, 10.32),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (1.67568, -6.1532e-04, -1.43803e-05, -1.12883e-06),
    14: (8.33449, 4.65523e-05, -1.10901e-05, -7.15697e-07),
}  # fmt: skip


def rows(d3, d11, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (22.97, 1.2, (2.14352, 17.8)),  # 1
        (19.412, 3.98, (1.7725, 49.6)),
        (66.573, d3, None),
        (33.962, 0.95, (1.883, 40.8)),
        (7.406, 3.3, None),  # 5
        (42.34, 0.9, (1.883, 40.8)),
        (10.414, 2.7, None),
        (-32.227, 0.8, (1.804, 46.6)),
        (267.592, 0.2, None),
        (18.171, 1.8, (1.94595, 18)),  # 10
        (229.649, d11, None),
        (INF, 0.8, None),  # 12: stop
        (9.011, 2.2, (1.57135, 53)),
        (-23.535, 0.2, None),
        (8.05, 2.4, (1.48749, 70.2)),  # 15
        (34.497, 0.7, (2.00069, 25.5)),
        (6.391, 1.46, None),
        (-23.58, 1.2, (1.48749, 70.2)),
        (-8.935, 0.5, None),
        (INF, d20, None),  # 20
        (13.392, 2.0, (1.48749, 70.2)),
        (109.205, d22, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8102605B2/example-1")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
