"""US7800833B2/example-6: zoom lens, 9 elements, 5.12 to 48.93 mm, f/3.21 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d17
    1: (5.12, 3.21, 39.99, 0.18, 16.03, 2.97, 3.9),
    2: (15.83, 4.92, None, 8.37, 8.55, 11.62, 3.62),
    3: (48.93, 6.0, None, 16.2, 1.75, 16.62, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.11417e-05, 4.77301e-09, -1.76384e-10, 5.67505e-13),
    5: (9.178, 8.69795e-05, -1.63148e-06, 8.03659e-09, -1.24224e-11),
    6: (0.265, 1.50147e-04, 7.13726e-06, -8.18039e-08, -8.5645e-09),
    9: (-1.493, -3.0542e-04, -3.72321e-06, 1.95408e-07, -4.53534e-09),
    11: (0.822, -1.07795e-03, -3.09591e-05, -1.21284e-06, 1.00402e-08),
    12: (-3.118, 4.44583e-04, 4.62513e-06, -3.41403e-07, 2.10091e-07),
    16: (0.0, 3.25824e-05, 4.25516e-07, 0.0, 0.0),
    17: (0.0, 1.37067e-04, -4.13492e-06, 7.46073e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (20.846, 0.8, (2.0017, 20.64)),  # 1
        (16.766, 0.1, None),
        (16.944, 3.62, (1.61881, 63.85)),
        (-97.907, d4, None),
        (-77.096, 0.8, (1.83481, 42.71)),  # 5
        (7.139, 2.58, None),
        (-210.704, 1.63, (2.10225, 16.79)),
        (-18.613, 0.8, (1.83481, 42.71)),
        (54.391, d9, None),
        (INF, 0.3, None),  # 10: stop
        (5.591, 2.49, (1.6935, 53.21)),
        (-19.444, 0.08, None),
        (5.57, 1.46, (1.497, 81.54)),
        (36.999, 0.71, (2.0033, 28.27)),
        (3.573, d15, None),  # 15
        (32.909, 3.0, (1.7433, 49.33)),
        (-14.495, d17, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7800833B2/example-6")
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
