"""US11009677B2/embodiment-7: zoom lens, 13 elements, 5.18 to 128.96 mm, f/1.65 to 3.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23
    1: (5.18, 1.65, 37.7, 0.6, 33.38, 8.79, 2.45, 2.39),
    2: (41.9, 3.3, 5.45, 26.66, 7.32, 3.03, 7.52, 3.08),
    3: (128.96, 3.71, 1.78, 33.18, 0.8, 0.6, 2.45, 10.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.987665, 3.94454e-05, -3.09449e-08, 2.03771e-09, -7.24252e-12),
    16: (0.0, -3.09846e-06, 6.81675e-08, 0.0, 0.0),
    20: (-0.94077, 9.88095e-05, 7.56724e-06, -4.15844e-07, 1.76028e-08),
    21: (240.133, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (69.16, 1.5, (1.85478, 24.8)),  # 1
        (32.965, 7.5, (1.497, 81.5)),
        (-1305.133, 0.15, None),
        (34.455, 4.46, (1.83481, 42.7)),
        (135.811, d5, None),  # 5
        (89.237, 0.9, (1.83481, 42.7)),
        (8.883, 4.89, None),
        (142.704, 0.7, (1.83481, 42.7)),
        (38.57, 1.78, None),
        (-27.066, 0.65, (1.7725, 49.6)),  # 10
        (38.265, 0.15, None),
        (22.543, 2.03, (1.95906, 17.5)),
        (47210.091, d13, None),
        (INF, d14, None),  # 14: stop
        (10.894, 4.71, (1.58313, 59.4)),  # 15
        (207.513, 4.82, None),
        (11.19, 0.6, (1.85478, 24.8)),
        (6.022, 3.58, (1.48749, 70.2)),
        (9.804, 2.58, None),
        (7.319, 1.95, (1.4971, 81.6)),  # 20
        (74.332, d21, None),
        (-67.779, 0.5, (1.834, 37.2)),
        (10.823, d23, None),
        (15.858, 2.69, (1.64769, 33.8)),
        (-22.191, 2.25, None),  # 25
        (INF, 1.72, (1.51633, 64.1)),
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11009677B2/embodiment-7")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
