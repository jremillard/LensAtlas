"""US11703669B2/example-3: zoom lens, 15 elements, 4.3 to 387.01 mm, f/1.89 to 7.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d9, d17, d18, d26, d28
    1: (4.3, 1.89, 37.2, 1.0, 75.95, 9.87, 5.18, 3.04),
    2: (16.71, 2.58, None, 37.97, 38.97, 4.34, 7.37, 6.38),
    3: (387.01, 7.78, None, 74.95, 2.0, 1.0, 1.0, 16.09),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 1.54002e-04, -3.90451e-07, 5.058e-10),
    11: (0.0, 1.24854e-04, 1.71524e-07, 1.23159e-10),
    19: (0.0, -5.94637e-05, 5.41774e-07, -1.54659e-09),
    20: (0.0, 1.4187e-04, 3.96335e-07, 5.82912e-10),
    29: (0.0, -3.19162e-04, -1.58383e-05, 1.8114e-07),
    30: (0.0, -2.06194e-04, -9.8591e-06, 1.31021e-07),
}  # fmt: skip


def rows(d9, d17, d18, d26, d28):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (149.942, 1.5, (2.0033, 28.3)),  # 1
        (66.975, 8.51, (1.437, 95.1)),
        (1167.318, 0.1, None),
        (79.643, 2.11, (1.92286, 18.9)),
        (100.254, 0.17, None),  # 5
        (83.623, 6.32, (1.437, 95.1)),
        (-2236.673, 0.1, None),
        (61.953, 4.3, (1.437, 95.1)),
        (194.321, d9, None),
        (-37.584, 1.0, (1.85135, 40.1)),  # 10
        (102.507, 0.48, None),
        (28.047, 1.0, (1.8515, 40.8)),
        (14.827, 4.18, None),
        (-50.916, 1.0, (1.8515, 40.8)),
        (14.999, 0.7, None),  # 15
        (17.787, 3.23, (1.95906, 17.5)),
        (121.436, d17, None),
        (INF, d18, None),  # 18: stop
        (17.929, 5.75, (1.58313, 59.4)),
        (-23.164, 1.0, None),  # 20
        (-72.907, 3.03, (1.497, 81.5)),
        (-17.116, 1.79, None),
        (67.41, 1.0, (1.9165, 31.6)),
        (9.058, 4.15, None),
        (17.769, 3.85, (1.497, 81.5)),  # 25
        (-11.081, d26, None),
        (-61.52, 0.73, (1.883, 40.8)),
        (9.529, d28, None),
        (156.124, 2.93, (1.68893, 31.2)),
        (-11.167, 2.0, None),  # 30
        (INF, 1.05, (1.51633, 64.1)),
        (INF, 3.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11703669B2/example-3")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
