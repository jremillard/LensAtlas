"""US8351128B2/example-4: zoom lens, 6 elements, 5.14 to 16.06 mm, f/2.87 to 5.25. Optiland 0.7.1.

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
    1: (5.14, 2.87, 33.29, 13.14, 4.38, 3.64),
    2: (12.42, 4.45, 17.32, 3.47, 12.09, 3.35),
    3: (19.7, 6.1, 11.13, 0.88, 19.38, 3.39),
    4: (8.79, 3.67, 23.79, 6.37, 8.45, 3.34),
    5: (16.06, 5.25, 13.56, 1.88, 15.74, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-100.455, -2.87034e-04, 1.09221e-05, -1.0933e-07, 2.18836e-10),
    2: (-2.90456, 1.50884e-03, -1.55942e-05, 7.48056e-07, 3.24702e-09),
    6: (-0.899595, 1.17592e-03, 1.59749e-05, 4.25349e-06, -2.13506e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (25.057, 1.25, (1.84954, 40.1)),  # 1
        (4.772, 1.63, None),
        (7.282, 1.9, (1.92286, 18.9)),
        (11.104, d4, None),
        (INF, -0.5, None),  # 5: stop
        (4.009, 1.7, (1.84954, 40.1)),
        (15.418, 0.5, (1.80809, 22.8)),
        (3.345, 0.68, None),
        (9.832, 1.05, (1.7725, 49.6)),
        (-25.356, 0.15, None),  # 10
        (INF, d11, None),
        (40.803, 1.4, (1.60311, 60.6)),
        (-23.082, d13, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8351128B2/example-4")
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
