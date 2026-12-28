"""US11009677B2/embodiment-3: zoom lens, 13 elements, 5.39 to 118.08 mm, f/1.65 to 3.71. Optiland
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
    1: (5.39, 1.65, 36.59, 0.6, 31.46, 8.27, 2.55, 2.36),
    2: (41.05, 3.3, 5.57, 25.13, 6.93, 2.81, 7.46, 2.91),
    3: (118.08, 3.71, 1.94, 31.26, 0.8, 0.6, 2.58, 10.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.03703, 4.08778e-05, -1.4938e-07, 3.24448e-09, -1.82767e-11),
    16: (0.0, -1.67961e-05, 4.5443e-08, 0.0, 0.0),
    20: (-1.09911, 1.41145e-04, 7.99012e-06, -3.88867e-07, 1.57087e-08),
    21: (133.69, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (66.469, 1.5, (1.85478, 24.8)),  # 1
        (31.563, 6.91, (1.497, 81.5)),
        (-1654.341, 0.15, None),
        (33.328, 4.31, (1.83481, 42.7)),
        (139.064, d5, None),  # 5
        (89.405, 0.9, (1.83481, 42.7)),
        (8.776, 5.21, None),
        (-103.937, 0.7, (1.83481, 42.7)),
        (89.28, 1.25, None),
        (-29.816, 0.65, (1.7725, 49.6)),  # 10
        (37.142, 0.15, None),
        (22.484, 1.99, (1.95906, 17.5)),
        (-20066.46, d13, None),
        (INF, d14, None),  # 14: stop
        (10.946, 4.48, (1.58313, 59.4)),  # 15
        (112.417, 5.32, None),
        (11.308, 0.6, (1.85478, 24.8)),
        (6.13, 3.4, (1.48749, 70.2)),
        (10.769, 2.34, None),
        (7.228, 2.35, (1.4971, 81.6)),  # 20
        (56.506, d21, None),
        (-74.314, 0.5, (1.834, 37.2)),
        (10.75, d23, None),
        (14.881, 2.72, (1.64769, 33.8)),
        (-23.826, 2.31, None),  # 25
        (INF, 1.72, (1.51633, 64.1)),
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11009677B2/embodiment-3")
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
