"""US8792047B2/example-6: zoom lens, 14 elements, 4.3 to 187 mm, f/2.87 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d22, d24, d27
    1: (4.3, 2.87, 37.76, 0.78, 32.19, 12.02, 1.9, 3.6, 9.2),
    2: (12.73, 5.0, 16.94, 16.76, 12.78, 5.16, 6.25, 2.81, 17.46),
    3: (187.0, 7.07, 1.19, 62.4, 0.84, -0.5, 3.74, 25.35, 14.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-10544.8, 1.39626e-05, 3.87206e-07, -9.23386e-09, 3.70772e-11, 6.86907e-14),
    7: (0.0128834, -1.05471e-04, 3.73155e-06, -1.97267e-08, -1.10223e-09, 6.60991e-12),
    13: (-0.617378, 2.53617e-05, -2.27818e-06, -1.35745e-08, 2.62605e-10, 0.0),
    14: (136.688, 1.10383e-04, -1.99129e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d22, d24, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (123.178, 1.0, (1.8061, 33.3)),  # 1
        (53.71, 5.65, (1.497, 81.5)),
        (-151.935, 0.18, None),
        (46.687, 3.0, (1.59282, 68.6)),
        (136.973, d5, None),  # 5
        (224.284, 0.7, (1.883, 40.8)),
        (8.432, 4.48, None),
        (-34.395, 0.5, (1.804, 46.6)),
        (28.199, 0.2, None),
        (16.766, 2.0, (1.94595, 18)),  # 10
        (85.065, d11, None),
        (INF, d12, None),  # 12: stop
        (9.843, 3.0, (1.55332, 71.7)),
        (-71.895, 2.09, None),
        (24.025, 0.5, (1.64769, 33.8)),  # 15
        (11.017, 0.35, None),
        (17.894, 0.5, (1.804, 46.6)),
        (7.506, 2.4, (1.48749, 70.2)),
        (-45.32, 0.3, None),
        (-512.184, 0.5, (1.43875, 94.9)),  # 20
        (40.427, 0.5, None),
        (INF, d22, None),
        (26.209, 1.5, (1.48749, 70.2)),
        (34.836, d24, None),
        (28.083, 2.5, (1.7495, 35.3)),  # 25
        (-23.563, 0.5, (1.94595, 18)),
        (-89.484, d27, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792047B2/example-6")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
