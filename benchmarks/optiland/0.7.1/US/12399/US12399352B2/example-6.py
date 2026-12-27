"""US12399352B2/example-6: zoom lens, 14 elements, 20.6 to 58.91 mm, f/4.12 to 6.31. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22, d24, d26
    1: (20.6, 4.12, 45.9, 0.69, 33.23, 3.91, 4.71, 6.84, 27.1),
    2: (35.03, 5.2, None, 10.05, 14.33, 2.99, 5.64, 22.21, 27.92),
    3: (58.91, 6.31, None, 23.93, 1.58, 0.58, 8.05, 28.13, 45.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 2.34212e-05, 2.65808e-07, -1.22942e-10, -1.2794e-11),
    24: (0.0, 2.47727e-05, 1.23081e-07, 1.2419e-09, -1.64146e-11),
}  # fmt: skip


def rows(d3, d11, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (55.873, 1.5, (1.76182, 26.5)),  # 1
        (51.326, 5.35, (1.71999, 50.2)),
        (161.429, d3, None),
        (129.661, 1.5, (1.8707, 40.7)),
        (18.545, 6.19, None),  # 5
        (91.584, 1.3, (1.755, 52.3)),
        (24.609, 6.73, None),
        (-36.819, 1.2, (1.497, 81.5)),
        (82.954, 0.25, None),
        (43.868, 5.83, (1.8919, 37.1)),  # 10
        (-66.028, d11, None),
        (-562.956, 3.0, (1.59282, 68.6)),
        (-53.369, 4.84, None),
        (INF, 0.8, None),  # 14: stop
        (32.842, 3.45, (1.55032, 75.5)),  # 15
        (-18.593, 1.0, (1.755, 52.3)),
        (-114.029, 4.2, None),
        (36.476, 1.0, (1.8707, 40.7)),
        (15.972, 5.33, (1.5941, 60.5)),
        (-43.901, d20, None),  # 20
        (45.177, 1.2, (1.8707, 40.7)),
        (19.683, d22, None),
        (-50.553, 2.5, (1.5311, 55.9)),
        (-38.515, d24, None),
        (-52.948, 4.01, (1.51742, 52.2)),  # 25
        (-32.289, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12399352B2/example-6")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
