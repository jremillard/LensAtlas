"""US11073684B2/data-4: zoom lens, 11 elements, 18.58 to 53.38 mm, f/3.64 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d19, d21
    1: (18.58, 3.64, 28.28, 1.1, 13.62, 3.76, 7.27, 18.85),
    2: (28.13, 4.15, 19.57, 11.98, 7.35, 3.2, 8.05, 25.06),
    3: (53.38, 5.29, 10.61, 27.44, 0.82, 1.1, 9.93, 41.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.2191e-05, -4.30589e-08, 3.99751e-10, -1.18058e-11),
    17: (0.0, 1.10442e-04, -7.36507e-07, 2.7019e-08, -1.59983e-10),
    18: (0.0, -9.4511e-04, 2.24365e-05, -3.76588e-07, 3.00125e-09),
    19: (0.0, -1.31918e-03, 2.72203e-05, -5.61796e-07, 4.26501e-09),
}  # fmt: skip


def rows(d3, d9, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (50.0, 1.48, (1.84666, 23.8)),  # 1
        (41.418, 4.76, (1.713, 53.9)),
        (203.27, d3, None),
        (36.287, 1.0, (1.95375, 32.3)),
        (9.913, 4.91, None),  # 5
        (-42.835, 1.1, (1.76802, 49.2)),
        (37.51, 0.1, None),
        (20.227, 2.84, (1.92286, 20.9)),
        (-4006.687, d9, None),
        (INF, 1.83, (1.59282, 68.6)),  # 10
        (-23.12, 1.5, None),
        (INF, 2.18, None),  # 12: stop
        (22.78, 4.7, (1.53775, 74.7)),
        (-9.334, 1.0, (1.80518, 25.4)),
        (-17.675, 0.57, None),  # 15
        (-9.5, 2.9, (1.834, 37.2)),
        (-9.226, d17, None),
        (14.158, 1.0, (1.85135, 40.1)),
        (7.73, d19, None),
        (33.857, 2.83, (1.58144, 40.8)),  # 20
        (-603.167, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11073684B2/data-4")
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
