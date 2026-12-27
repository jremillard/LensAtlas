"""US7974017B2/example-1: zoom lens, 7 elements, 5.07 to 24.35 mm, f/2.88 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (5.07, 2.88, 42.155, 17.41, 1.0, 2.1, 2.0),
    2: (11.51, 4.38, None, 6.09, 5.19, 4.03, 1.97),
    3: (24.35, 6.0, None, 1.5, 13.91, 5.89, 1.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.20847e-04, -5.71991e-06, 5.00877e-08, 0.0),
    2: (0.0, -4.56869e-05, -1.68478e-06, -3.14664e-07, 1.49291e-09),
    6: (0.0, -6.82322e-04, -1.81824e-05, -1.16955e-06, 0.0),
    7: (0.0, 3.1692e-04, -1.93076e-05, -4.66867e-07, 0.0),
    13: (0.0, 1.98305e-04, -1.3164e-05, 0.0, 0.0),
    14: (0.0, 5e-04, 0.0, 0.0, 0.0),
    15: (0.0, 9.87383e-04, -8.17534e-06, 1.62332e-07, -3.43516e-09),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-48.083, 0.7, (1.85135, 40.1)),  # 1
        (6.768, 1.4, None),
        (10.334, 1.9, (2.0017, 20.64)),
        (26.408, d4, None),
        (INF, 0.0, None),  # 5: stop
        (6.002, 2.15, (1.497, 81.54)),
        (-11.385, 0.05, None),
        (5.479, 1.7, (1.883, 40.76)),
        (68.227, 0.5, (2.0033, 28.27)),
        (3.568, 1.65, None),  # 10
        (INF, d11, None),
        (-49.269, 0.7, (1.497, 81.54)),
        (25.077, d13, None),
        (19.132, 1.9, (1.85135, 40.1)),
        (-17.405, d15, None),  # 15
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7974017B2/example-1")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
