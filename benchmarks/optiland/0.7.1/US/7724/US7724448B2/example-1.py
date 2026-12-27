"""US7724448B2/example-1: zoom lens, 8 elements, 5.1 to 49.09 mm, f/5.99 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 5.99, 38.6, 0.3, 8.57, 1.0, 6.82),
    2: (14.75, 9.26, None, 3.9, 3.52, 7.02, 9.24),
    3: (49.09, 11.0, None, 10.91, 0.49, 14.19, 2.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.59428e-05, 9.09943e-08, 0.0, 0.0),
    4: (0.0, 9.06376e-04, -3.82527e-05, 7.08506e-07, -4.78046e-09),
    5: (0.0, 2.02837e-03, 8.05374e-05, -8.42827e-08, -6.53433e-09),
    8: (0.0, -2.12944e-03, -1.32698e-05, 1.19902e-06, -5.66577e-09),
    10: (0.0, -1.49814e-03, -1.54456e-04, -4.31939e-06, -6.9811e-08),
    11: (0.0, 4.41037e-03, -2.49679e-07, 3.44841e-06, -2.95705e-08),
    13: (0.0, 7.23212e-04, 3.44135e-04, 0.0, 0.0),
    15: (0.0, 3e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (15.349, 0.5, (1.94595, 17.98)),  # 1
        (11.357, 3.5, (1.7725, 49.6)),
        (363.846, d3, None),
        (-8871.915, 0.5, (1.83481, 42.71)),
        (5.391, 1.65, None),  # 5
        (16.952, 1.5, (1.94595, 17.98)),
        (-20.046, 0.5, (1.7725, 49.6)),
        (7.09, d8, None),
        (INF, 0.3, None),  # 9: stop
        (2.885, 1.5, (1.497, 81.54)),  # 10
        (-16.218, 0.1, None),
        (3.814, 0.5, (2.0017, 20.64)),
        (2.544, d13, None),
        (-9.459, 1.5, (1.7432, 49.34)),
        (-6.453, d15, None),  # 15
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7724448B2/example-1")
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
