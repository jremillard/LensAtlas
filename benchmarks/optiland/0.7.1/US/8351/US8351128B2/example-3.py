"""US8351128B2/example-3: zoom lens, 6 elements, 6.05 to 19.5 mm, f/2.88 to 5.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (6.05, 2.88, 29.42, 13.7, 4.93, 4.3),
    2: (15.12, 4.52, 14.38, 3.04, 12.22, 5.36),
    3: (23.79, 6.17, 9.25, 0.44, 19.51, 6.42),
    4: (10.63, 3.69, 18.22, 6.04, 8.57, 4.83),
    5: (19.5, 5.35, 11.24, 1.44, 15.86, 5.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-39.6866, -8.54999e-04, 1.02162e-05, -6.66055e-08, 2.90934e-10),
    2: (-3.56714, 1.18808e-03, -5.20546e-05, 5.33892e-07, 1.66565e-08),
    6: (-0.955343, 1.1449e-03, 1.05381e-05, 3.96259e-06, -1.90053e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (14.025, 1.0, (1.84954, 40.1)),  # 1
        (4.307, 1.5, None),
        (8.432, 1.65, (1.92286, 18.9)),
        (13.747, d4, None),
        (INF, -0.3, None),  # 5: stop
        (4.094, 1.7, (1.84954, 40.1)),
        (14.36, 0.5, (1.80809, 22.8)),
        (3.553, 0.8, None),
        (12.687, 1.1, (1.7725, 49.6)),
        (-22.698, 0.1, None),  # 10
        (INF, d11, None),
        (25.054, 1.3, (1.60311, 60.6)),
        (166.191, d13, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8351128B2/example-3")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
