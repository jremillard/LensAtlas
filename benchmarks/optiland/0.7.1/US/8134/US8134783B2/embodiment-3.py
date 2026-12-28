"""US8134783B2/embodiment-3: zoom lens, 11 elements, 6.44 to 74.41 mm, f/2 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d19, d22
    1: (6.44, 2.0, 29.2, 0.8, 24.77, 9.2, 1.16, 1.81, 10.1),
    2: (20.06, 2.9, 10.18, 15.0, 8.56, 6.53, 2.46, 2.74, 13.25),
    3: (74.41, 3.5, 2.77, 26.46, 3.0, 1.45, 4.31, 9.36, 6.42),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    13: (-1.04021, -8.59213e-05, 1.85956e-04, -1.01902e-04, 3.69765e-05, -6.93498e-06, 5.71959e-07, 0.0, -1.88292e-09),
}  # fmt: skip


def rows(d5, d11, d12, d18, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (65.395, 1.5, (2.105, 17.2)),  # 1
        (43.93, 4.82, (1.497, 81.5)),
        (-104.107, 0.2, None),
        (29.151, 2.79, (1.83481, 42.7)),
        (56.294, d5, None),  # 5
        (41.126, 0.9, (1.83481, 42.7)),
        (12.363, 4.73, None),
        (-21.945, 0.75, (1.60311, 60.6)),
        (12.475, 1.65, None),
        (15.369, 1.69, (1.92286, 18.9)),  # 10
        (31.922, d11, None),
        (INF, d12, None),  # 12: stop
        (9.798, 3.34, (1.58313, 59.4)),
        (81.572, 3.98, None),
        (15.028, 0.7, (2.105, 17.2)),  # 15
        (8.998, 1.09, None),
        (78.174, 1.35, (1.84666, 23.8)),
        (-100.308, d18, None),
        (INF, d19, None),
        (15.407, 0.8, (1.84666, 23.8)),  # 20
        (9.67, 2.76, (1.804, 46.6)),
        (671.415, d22, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8134783B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
