"""US7692872B2/example-12: zoom lens, 9 elements, 5.15 to 48.87 mm, f/3.36 to 5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.15, 3.36, 40.73, 0.31, 15.45, 3.78, 4.54),
    2: (8.81, 4.23, 24.255, 3.41, 11.12, 8.22, 4.04),
    3: (15.79, 4.74, 13.795, 8.39, 7.82, 11.82, 4.06),
    4: (28.07, 5.31, 7.93, 12.52, 4.28, 14.78, 5.18),
    5: (48.87, 5.96, 4.605, 16.07, 1.69, 17.43, 3.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.972, 4.13394e-06, 4.63395e-08, -6.50879e-10, 2.90626e-12),
    4: (-0.111, -6.14674e-05, -3.33679e-07, 2.92803e-08, -2.45626e-10),
    5: (0.413, 3.81035e-05, 2.66968e-06, -4.09971e-07, 1.54581e-09),
    8: (-4.603, -3.96628e-04, -3.58192e-06, 3.21097e-07, -1.28816e-08),
    10: (0.157, -1.15088e-03, -2.04327e-05, -1.90641e-06, 5.82253e-08),
    11: (-0.203, 4.53698e-04, 5.77349e-06, -2.08968e-06, 1.93213e-07),
    15: (0.0, -2.25008e-04, 1.13444e-05, 2.19589e-08, -4.77186e-09),
    16: (0.0, -1.39272e-04, 9.25184e-07, 4.18731e-07, -9.51364e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (22.671, 0.8, (2.0017, 20.64)),  # 1
        (16.396, 3.45, (1.7725, 49.6)),
        (-1488.59, d3, None),
        (1299.471, 0.8, (1.83481, 42.71)),
        (6.672, 2.32, None),  # 5
        (104.804, 2.16, (1.92286, 20.88)),
        (-11.068, 0.8, (1.83481, 42.71)),
        (28.36, d8, None),
        (INF, 0.3, None),  # 9: stop
        (4.896, 2.31, (1.497, 81.54)),  # 10
        (-14.013, 0.1, None),
        (5.674, 1.29, (1.83215, 52.64)),
        (7.987, 0.49, (2.0033, 28.27)),
        (3.398, d14, None),
        (-181.101, 2.51, (1.7433, 49.33)),  # 15
        (-11.855, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.4, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7692872B2/example-12")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
