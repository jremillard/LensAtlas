"""US8792047B2/example-7: zoom lens, 13 elements, 3.6 to 340 mm, f/3.5 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d24
    1: (3.6, 3.5, 42.12, 0.5, 29.12, 17.55, 2.28, 2.85, 9.65),
    2: (14.51, 5.0, 14.95, 20.5, 9.42, 2.6, 2.57, 7.32, 21.03),
    3: (340.0, 9.0, 0.65, 79.15, 1.17, 0.0, 11.94, 37.74, 1.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (92734.2, 3.81002e-05, -3.08623e-07, 9.42749e-10, 0.0),
    7: (-0.101331, 2.19036e-05, 1.40543e-06, -2.72919e-08, 0.0),
    13: (-0.0851411, -1.17522e-04, -1.30376e-07, -2.15967e-08, 2.62605e-10),
    14: (-34.9998, -2.57554e-05, -4.66479e-07, 0.0, 0.0),
    19: (-1.12299, 1.68053e-06, 6.56435e-07, 1.63883e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (110.42, 0.5, (1.883, 40.8)),  # 1
        (49.37, 6.95, (1.59282, 68.6)),
        (-1197.279, 0.18, None),
        (46.135, 4.25, (1.43875, 94.9)),
        (219.343, d5, None),  # 5
        (3857.846, 0.5, (1.883, 40.8)),
        (8.384, 5.38, None),
        (-37.53, 0.5, (1.7725, 49.6)),
        (26.886, 0.2, None),
        (18.126, 2.0, (2.00178, 19.3)),  # 10
        (104.14, d11, None),
        (INF, d12, None),  # 12: stop
        (10.094, 3.0, (1.55332, 71.7)),
        (-75.681, 1.46, None),
        (26.802, 0.5, (1.64769, 33.8)),  # 15
        (10.724, 0.37, None),
        (13.612, 0.5, (1.7432, 49.3)),
        (7.503, 3.45, (1.456, 90.3)),
        (-36.264, d19, None),
        (51.283, 0.5, (1.51633, 64.1)),  # 20
        (16.483, d21, None),
        (24.725, 2.4, (1.7859, 44.2)),
        (-29.675, 0.5, (1.92286, 18.9)),
        (-86.407, d24, None),
        (INF, 0.5, (1.51633, 64.1)),  # 25
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792047B2/example-7")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
