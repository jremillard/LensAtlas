"""US7859765B2/example-15: zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.43 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d14, d16
    1: (6.46, 3.43, 33.525, 0.4, 14.32, 5.37, 7.9),
    2: (10.9, 4.43, None, 3.4, 6.23, 8.35, 10.01),
    3: (18.61, 6.0, None, 0.5, 1.8, 19.83, 5.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.7749e-04, -1.55278e-05, -6.83985e-07, 0.0),
    6: (23.898, 4.7395e-05, -1.10132e-06, -1.3805e-06, 7.82556e-08),
    9: (0.0, -2.27353e-05, 5.04715e-06, -4.74407e-07, 1.83306e-08),
    11: (0.0, -3.96094e-05, 5.49406e-06, -1.74382e-08, 0.0),
    14: (0.0, 1.28142e-03, 2.91554e-05, 5e-06, 0.0),
    15: (0.0, -1.21219e-04, 4.2844e-05, -4.23539e-06, 1.57593e-07),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.7, (1.883, 40.76)),  # 1
        (9.152, 1.21, None),
        (INF, 6.5, (1.883, 40.76)),
        (-1000.0, 0.2, None),
        (51.283, 1.5, (1.8061, 40.92)),  # 5
        (-21.625, d6, None),
        (-15.169, 0.8, (1.883, 40.76)),
        (11.431, 1.54, (1.82114, 24.06)),
        (-89.018, d9, None),
        (INF, -0.5, None),  # 10: stop
        (5.63, 2.3, (1.58313, 59.38)),
        (7.689, 0.6, (1.84666, 23.78)),
        (4.717, 2.5, (1.59201, 67.02)),
        (562.504, d14, None),
        (-7.272, 1.0, (1.52542, 55.78)),  # 15
        (-7.839, d16, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.27, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.36, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7859765B2/example-15")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
