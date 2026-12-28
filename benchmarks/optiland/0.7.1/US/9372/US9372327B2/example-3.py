"""US9372327B2/example-3: zoom lens, 11 elements, 5.13 to 97.01 mm, f/3.7 to 6.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22
    1: (5.13, 3.7, 33.59, 0.7, 22.68, 5.5, 5.57),
    2: (34.25, 5.62, 6.46, 20.27, 3.21, 1.57, 18.45),
    3: (97.01, 6.92, 2.29, 29.56, 1.33, 25.34, 4.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.104388, -4.206e-04, -2.31712e-05, 5.05033e-07, -5.60137e-08),
    14: (-6.23141, 1.02032e-04, -2.12332e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (49.142, 1.0, (1.85478, 24.8)),  # 1
        (30.028, 2.9, (1.497, 81.5)),
        (579.637, 0.2, None),
        (29.581, 2.2, (1.6968, 55.5)),
        (116.032, d5, None),  # 5
        (152.158, 0.65, (1.804, 46.6)),
        (6.515, 3.88, None),
        (-16.396, 0.5, (1.6968, 55.5)),
        (58.903, 0.2, None),
        (15.09, 1.25, (1.95906, 17.5)),  # 10
        (45.612, d11, None),
        (INF, 0.46, None),  # 12: stop
        (6.052, 2.2, (1.55332, 71.7)),
        (-18.24, 1.16, None),
        (14.479, 0.7, (1.8061, 33.3)),  # 15
        (4.649, 0.42, None),
        (5.639, 1.4, (1.497, 81.5)),
        (9.004, 0.9, None),
        (INF, d19, None),
        (18.2, 1.8, (1.883, 40.8)),  # 20
        (-32.07, 0.5, (1.80518, 25.4)),
        (62.872, d22, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9372327B2/example-3")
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
