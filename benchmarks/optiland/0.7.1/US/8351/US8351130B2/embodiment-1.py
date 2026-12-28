"""US8351130B2/embodiment-1: zoom lens, 10 elements, 5.05 to 21.78 mm, f/2.87 to 3.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d11, d18, d20, d22
    1: (5.05, 2.87, 34.63, 0.7, 23.1, 7.67, 3.4, 2.68, 7.24),
    2: (12.8, 4.1, 16.85, 9.76, 11.85, 1.5, 1.96, 3.38, 15.51),
    3: (51.09, 5.58, 4.34, 27.98, 2.96, 1.52, 11.5, 8.81, 11.84),
    4: (6.6, 3.32, 30.4, 2.55, 20.19, 3.75, 3.26, 2.89, 9.05),
    5: (21.78, 3.9, 10.09, 19.2, 3.91, 6.08, 1.73, 7.09, 17.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.139314, -2.16938e-06, 1.16365e-08, 6.06296e-11),
    4: (-17.6207, 4.07411e-07, 2.50396e-08, 3.1954e-13),
    12: (-1.81829, 1.69626e-04, -1.4748e-06, 3.16354e-08),
    13: (-185.61, 4.21676e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (38.8, 1.0, (1.8061, 33.3)),  # 1
        (22.764, 0.2, None),
        (19.726, 4.0, (1.59282, 68.6)),
        (-176.534, d4, None),
        (79.907, 0.7, (1.883, 40.8)),  # 5
        (6.933, 3.4, None),
        (-25.187, 0.7, (1.83481, 42.7)),
        (37.268, 0.2, None),
        (15.164, 1.8, (1.94595, 18)),
        (97.721, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (9.29, 3.0, (1.58313, 59.4)),
        (-66.004, 1.8, None),
        (27.259, 0.7, (1.84666, 23.9)),
        (9.43, 0.8, None),  # 15
        (18.844, 2.0, (1.48749, 70.2)),
        (-14.45, 0.3, None),
        (INF, d18, None),
        (175.842, 1.0, (1.48749, 70.2)),
        (13.567, d20, None),  # 20
        (14.017, 2.0, (1.48749, 70.2)),
        (4258.686, d22, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8351130B2/embodiment-1")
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
