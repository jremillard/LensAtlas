"""US8184388B2/example-5: zoom lens, 10 elements, 6.558 to 19.133 mm, f/3.55 to 4.4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d20
    1: (6.5581, 3.55, 31.44905, 0.65, 9.78494, 5.01853, 8.32001),
    2: (11.1269, 3.9214, None, 5.64938, 4.7927, 2.95736, 10.3811),
    3: (19.133, 4.4003, None, 9.95713, 0.47, 0.86209, 12.47654),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -9.1918e-05, -1.045e-07, 0.0),
    19: (0.0, -3.1583e-05, 2.1705e-06, 0.0),
    20: (0.0, 1.74e-03, 3.47e-05, 2.8e-06),
}  # fmt: skip


def rows(d6, d11, d14, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (24.1815, 0.6, (1.84666, 23.78)),  # 1
        (8.4567, 2.21, None),
        (INF, 8.8, (1.90366, 31.32)),
        (INF, 0.25, None),
        (19.9143, 1.7, (1.71999, 50.23)),  # 5
        (-18.2418, d6, None),
        (-25.3495, 0.54, (1.7725, 49.6)),
        (14.0525, 0.52, None),
        (-1566.4118, 0.52, (1.71999, 50.23)),
        (7.124, 1.2, (1.84666, 23.78)),  # 10
        (25.6235, d11, None),
        (INF, 0.5, None),  # 12: stop
        (10.2144, 1.35, (1.58913, 61.14)),
        (35.516, d14, None),
        (6.2851, 2.8291, (1.6935, 53.21)),  # 15
        (16.5815, 0.759, (1.63387, 23.38)),
        (100.0, 0.68, (1.92286, 20.88)),
        (5.9861, 0.35, None),
        (6.0036, 2.0, (1.52542, 55.78)),
        (151.7724, d20, None),  # 20
        (INF, 0.42, (1.55, 67)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8184388B2/example-5")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
