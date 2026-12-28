"""US7885013B2/example-3: zoom lens, 9 elements, 5.09 to 49.16 mm, f/3.23 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (5.09, 3.23, 40.46, 0.18, 16.03, 2.8, 3.99),
    2: (8.83, 4.16, 23.585, 3.42, 12.14, 7.98, 3.36),
    3: (15.82, 4.93, 13.445, 8.36, 8.57, 11.59, 3.67),
    4: (28.27, 5.67, 7.715, 12.73, 5.7, 15.14, 3.36),
    5: (49.16, 6.0, 4.49, 16.17, 1.75, 16.56, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 7.3461e-06, 3.10401e-09, -2.13114e-10, 1.2124e-12),
    5: (9.661, 1.06284e-05, -1.57115e-06, 3.70202e-08, -2.77466e-10),
    6: (0.42, 2.60126e-05, 4.72986e-06, -4.04118e-07, 3.4161e-09),
    10: (-1.493, -3.503e-04, -1.64241e-06, 1.22037e-07, -6.35735e-09),
    12: (1.007, -1.10618e-03, -2.7754e-05, -2.42568e-06, 9.10635e-09),
    13: (-5.208, 3.37105e-04, 9.77823e-06, -2.56919e-06, 2.7429e-07),
    17: (0.0, 6.21981e-05, -2.54082e-06, 0.0, 0.0),
    18: (0.0, 1.38383e-04, -5.28746e-06, 5.23493e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (24.863, 0.8, (2.0017, 20.64)),  # 1
        (17.312, 0.1, None),
        (17.21, 3.62, (1.7725, 49.6)),
        (-191.434, d4, None),
        (-246.633, 0.8, (1.83481, 42.71)),  # 5
        (6.889, 2.58, None),
        (-335.277, 1.62, (2.10225, 16.79)),
        (-19.22, 0.1, None),
        (-17.266, 0.8, (1.83481, 42.71)),
        (57.203, d10, None),  # 10
        (INF, 0.3, None),  # 11: stop
        (5.805, 2.49, (1.6935, 53.21)),
        (-19.58, 0.12, None),
        (5.46, 1.46, (1.497, 81.54)),
        (36.68, 0.78, (2.0033, 28.27)),  # 15
        (3.621, d16, None),
        (30.856, 2.96, (1.7433, 49.33)),
        (-14.638, d18, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-3")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
