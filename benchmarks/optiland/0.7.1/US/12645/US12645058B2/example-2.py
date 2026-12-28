"""US12645058B2/example-2: zoom lens, 10 elements, 55.7 to 203.7 mm, f/5.1 to 7.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18
    1: (55.7, 5.1, 13.78, 16.02, 22.16, 2.91, 11.09, 29.61),
    2: (89.31, 6.05, 8.7, 30.32, 16.1, 1.02, 8.97, 39.68),
    3: (203.7, 7.24, 3.84, 56.47, 4.12, 1.0, 1.73, 58.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 6.52836e-05, 1.80332e-07, -2.40292e-09, 3.90789e-11, -1.26282e-13),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (45.531, 1.5, (1.91082, 35.2)),  # 1
        (33.042, 5.15, (1.497, 81.5)),
        (-301.422, d3, None),
        (-53.807, 0.8, (1.7725, 49.6)),
        (15.485, 2.23, (2.0509, 26.9)),  # 5
        (28.905, d6, None),
        (INF, 0.38, None),  # 7: stop
        (21.214, 3.3, (1.48749, 70.2)),
        (-217.922, 6.03, None),
        (-19.999, 1.0, (1.84666, 23.9)),  # 10
        (-37.377, d11, None),
        (24.246, 3.39, (1.497, 81.5)),
        (-24.401, 2.49, None),
        (-39.7, 1.9, (1.5311, 55.9)),
        (-45.15, d15, None),  # 15
        (-642.141, 1.5, (1.89286, 20.4)),
        (-40.848, 0.7, (1.7725, 49.6)),
        (22.945, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12645058B2/example-2")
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
