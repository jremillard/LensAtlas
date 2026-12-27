"""US8711489B2/example-1-1: zoom lens, 11 elements, 12.241 to 48.974 mm, f/3.57 to 6.43. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d8, d15, d17
    1: (12.241, 3.57, 44.865, 7.9505, 28.0215, 2.0, 4.3941),
    2: (24.483, 4.79, None, 8.3129, 12.3494, 5.3427, 16.3611),
    3: (48.974, 6.43, None, 5.4557, 1.6162, 15.2915, 20.0028),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.2653e-05, -1.6312e-07, 1.8274e-09, -9.6923e-12, 1.9376e-14),
    4: (0.0, -2.7562e-05, -2.9674e-07, 2.1253e-09, -1.3746e-11, 2.6063e-14),
    9: (0.0, -2.4478e-05, -7.4257e-07, 3.0322e-08, -5.5238e-10, 4.9598e-12),
    10: (0.0, 7.157e-05, -6.8993e-07, 2.9439e-08, -5.7702e-10, 5.689e-12),
    18: (0.0, 8.845e-05, -2.6679e-06, 4.235e-08, -3.7291e-10, 1.4152e-12),
    19: (0.0, 9.6408e-05, -2.3884e-06, 3.2859e-08, -2.5318e-10, 8.4509e-13),
}  # fmt: skip


def rows(d6, d8, d15, d17):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (64.39, 1.95, (1.788, 47.37)),  # 1
        (16.6323, 6.37, None),
        (60.0, 1.5, (1.58313, 59.38)),
        (16.6012, 2.63, None),
        (25.4912, 4.47, (1.84666, 23.78)),  # 5
        (944.5098, d6, None),
        (-23.3996, 1.2, (1.788, 47.37)),
        (-100.0, d8, None),
        (14.4588, 4.15, (1.58313, 59.38)),
        (-33.2321, 1.07, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (27.1904, 2.91, (1.56732, 42.82)),
        (-135.717, 0.94, (1.91082, 35.25)),
        (10.3769, 3.96, (1.497, 81.54)),
        (-19.5832, d15, None),  # 15
        (108.8658, 0.86, (1.7725, 49.6)),
        (14.0873, d17, None),
        (-80.0, 2.5, (1.5311, 55.91)),
        (-66.8694, 3.43, None),
        (-80.0, 3.4, (1.7847, 26.29)),  # 20
        (-26.1235, 12.47, None),
        (INF, 4.08, (1.51633, 64.14)),
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8711489B2/example-1-1")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
