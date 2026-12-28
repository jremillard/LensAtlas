"""US7589908B2/example-3: zoom lens, 11 elements, 4.67 to 68.2 mm, f/1.85 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.67, 1.85, 29.86, 0.7, 19.02, 8.02, 4.59),
    2: (22.19, 2.95, 6.89, 14.25, 5.47, 3.27, 9.34),
    3: (68.2, 3.3, 2.25, 19.01, 0.7, 10.75, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.205475, -5.07587e-05, -6.8714e-07, 1.11739e-08),
    13: (-63.2108, 6.09935e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (39.914, 1.15, (1.84666, 23.9)),  # 1
        (21.357, 4.9, (1.60311, 60.6)),
        (-798.513, 0.18, None),
        (20.011, 3.05, (1.6968, 55.5)),
        (57.339, d5, None),  # 5
        (53.625, 0.7, (1.883, 40.8)),
        (5.288, 2.25, None),
        (-17.244, 0.6, (1.788, 47.4)),
        (14.154, 0.6, None),
        (11.629, 1.4, (1.92286, 18.9)),  # 10
        (108.219, d11, None),
        (9.466, 2.8, (1.58313, 59.4)),
        (-54.703, 1.2, None),
        (INF, 2.1, None),  # 14: stop
        (52.536, 0.6, (1.80518, 25.4)),  # 15
        (9.082, 0.3, None),
        (14.702, 1.6, (1.6968, 55.5)),
        (-40.832, d18, None),
        (13.434, 2.0, (1.6968, 55.5)),
        (-15.798, 0.55, (1.80518, 25.4)),  # 20
        (-72.463, d21, None),
        (INF, 1.5, (1.51633, 64.1)),
        (INF, 1.76, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589908B2/example-3")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
