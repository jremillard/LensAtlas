"""US7830616B2/example-4: zoom lens, 6 elements, 6.57 to 18.57 mm, f/3.3 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (6.57, 3.3, 33.4, 10.32, 4.34),
    2: (11.04, 4.3, None, 4.89, 8.55),
    3: (18.57, 6.1, None, 1.66, 15.64),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-1.75, 6.8403e-04, -1.3098e-05),
    7: (6.4, 4.0542e-04, -5.5291e-06),
    11: (0.0, 1.0613e-03, -5.8857e-07),
    12: (0.0, 1.6429e-03, -1.181e-05),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (43.6197, 0.8, (1.755, 52.3)),  # 1
        (5.8208, 2.0, None),
        (6.2898, 1.2, (1.8467, 23.8)),
        (7.7463, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.6351, 1.4, (1.5891, 61.2)),
        (-17.3886, 0.2, None),
        (4.9282, 1.5, (1.7292, 54.7)),
        (-11.0829, 0.5, (1.801, 35)),
        (3.0545, d10, None),  # 10
        (74.3455, 1.8, (1.5327, 56.2)),
        (-10.6382, 2.8, None),
        (INF, 0.3, (1.5444, 70.5)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5163, 64.1)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830616B2/example-4")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
