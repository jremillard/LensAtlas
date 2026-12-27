"""US8154648B2/example-5: zoom lens, 8 elements, 5.02 to 23.86 mm, f/2.86 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (5.02, 2.86, 41.81, 17.29, 3.64, 2.88),
    2: (11.41, 4.53, None, 5.69, 10.39, 1.99),
    3: (23.86, 6.0, None, 0.2, 21.35, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.62111e-04, -6.07086e-06, 5.9697e-08, 0.0),
    2: (0.0, 1.2231e-04, -1.34058e-05, -1.94237e-07, 0.0),
    4: (0.0, -1.65315e-04, 3.772e-06, -3.58859e-08, 0.0),
    6: (0.0, -5.94521e-04, -1.58611e-05, 3.19594e-07, 0.0),
    7: (0.0, 2.30559e-04, -3.27821e-06, 2.12462e-06, 0.0),
    14: (0.0, 6.53464e-05, -1.31379e-04, 7.46808e-06, -3.35062e-09),
    15: (0.0, 1.36585e-03, -1.67655e-04, 7.06557e-06, 3.48165e-08),
    16: (0.0, 2.4134e-03, -2.91695e-04, 1.12706e-05, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (-125.379, 0.85, (1.85135, 40.1)),  # 1
        (6.533, 1.53, None),
        (10.567, 1.76, (2.00178, 19.3)),
        (21.169, d4, None),
        (INF, 0.0, None),  # 5
        (4.591, 1.6, (1.58313, 59.38)),
        (32.489, 0.1, None),
        (10.167, 1.01, (1.883, 40.76)),
        (14.013, 0.6, (1.84666, 23.78)),
        (3.99, 0.6, None),  # 10
        (8.61, 1.0, (1.65475, 38.56)),
        (-35.265, 0.3, None),
        (INF, d13, None),  # 13: stop
        (-14.6, 1.81, (1.55332, 71.68)),
        (-6.184, d15, None),  # 15
        (-6.509, 0.85, (1.5254, 56.25)),
        (-16.639, 0.3, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8154648B2/example-5")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
