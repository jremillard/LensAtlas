"""US7817347B2/example-9: zoom lens, 8 elements, 5.1 to 49.28 mm, f/3.99 to 6. Optiland 0.7.1.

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
    1: (5.1, 3.99, 40.43, 0.3, 14.68, 5.67, 5.39),
    2: (14.79, 5.41, None, 8.84, 5.92, 9.34, 8.34),
    3: (49.28, 6.0, None, 20.09, 1.47, 15.46, 3.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.35896e-05, -2.6949e-08, 0.0, 0.0),
    4: (0.0, 1.11996e-03, -5.27085e-05, 1.0279e-06, -8.27781e-09),
    5: (0.0, 1.14365e-03, 3.28026e-05, -2.56467e-06, -1.82498e-08),
    8: (0.0, -3.36403e-04, -2.39068e-05, 4.13921e-07, -5.00834e-09),
    10: (0.0, -8.40786e-04, -2.45662e-05, -3.78182e-06, -7.30622e-08),
    11: (0.0, 7.01731e-04, -6.28115e-05, 2.56803e-06, -2.74507e-08),
    13: (0.0, 1.25269e-04, 8.07357e-05, 0.0, 0.0),
    14: (0.003, -5.52596e-05, 4.86922e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (16.961, 0.5, (2.0033, 28.272)),  # 1
        (14.77, 4.0, (1.43875, 94.93)),
        (-53.613, d3, None),
        (-34.831, 0.8, (1.85135, 40.1)),
        (5.706, 2.4, None),  # 5
        (-100.668, 1.6, (2.0017, 20.64)),
        (-10.639, 0.6, (1.7725, 49.6)),
        (-637.39, d8, None),
        (INF, 0.3, None),  # 9: stop
        (4.308, 2.35, (1.497, 81.54)),  # 10
        (-22.956, 0.1, None),
        (4.628, 0.7, (2.11753, 16.79)),
        (3.321, d13, None),
        (47.653, 1.6, (1.76802, 49.24)),
        (-47.407, d15, None),  # 15
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7817347B2/example-9")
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
