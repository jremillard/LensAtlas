"""US7969661B2/example-3: zoom lens, 8 elements, 14.28 to 41.22 mm, f/3.64 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d14
    1: (14.28, 3.64, 41.6, 29.769, 9.781),
    2: (24.25, 4.49, None, 12.196, 20.766),
    3: (41.22, 5.77, None, 1.834, 39.603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4735, -8.1098e-06, -7.8008e-08, 3.0281e-10, -3.2616e-12),
    15: (-0.5651, 3.9089e-05, 6.4383e-07, -1.9877e-09, 0.0),
    16: (0.0398, 6.9134e-05, 5.3315e-07, -6.7037e-10, -1.1823e-12),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (270.688, 1.951, (1.7725, 49.6)),  # 1
        (11.214, 4.795, None),
        (18.737, 3.672, (1.84666, 23.78)),
        (31.007, d4, None),
        (21.11, 2.618, (1.83481, 42.71)),  # 5
        (INF, 3.246, None),
        (INF, 0.9, None),  # 7: stop
        (17.073, 3.84, (1.497, 81.54)),
        (-19.664, 0.907, (1.90366, 31.32)),
        (17.527, 4.416, None),  # 10
        (120.767, 2.1, (1.6968, 55.53)),
        (-29.574, 2.145, None),
        (101.163, 2.059, (1.62004, 36.26)),
        (-79.934, d14, None),
        (-23.233, 2.2, (1.58313, 59.38)),  # 15
        (-22.235, 11.3, None),
        (INF, 4.082, (1.51633, 64.14)),
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7969661B2/example-3")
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
    # From surface 16, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
