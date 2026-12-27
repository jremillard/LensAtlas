"""US7593167B2/example-6: zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.89 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (5.8, 2.89, 38.285, 16.94, 6.65, 1.3),
    2: (11.5, 3.95, None, 6.53, 6.82, 5.38),
    3: (22.2, 6.0, None, 1.5, 6.82, 13.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.96485e-04, 3.58482e-05, -9.13819e-07, 7.87055e-09),
    2: (0.0, -1.17758e-03, 2.7179e-05, -4.34015e-07, -2.58636e-08),
    6: (-0.271, -1.5577e-04, -1.24411e-05, 1.56677e-06, 0.0),
    9: (5.238, 1.1579e-03, 1.61626e-05, 1.90077e-06, 7.47798e-07),
    10: (-0.261, -2.5082e-04, -2.6163e-05, -1.29687e-06, 4.23771e-08),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-62.729, 0.7, (1.883, 40.76)),  # 1
        (5.852, 1.51, None),
        (11.451, 1.66, (2.00069, 25.46)),
        (56.559, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.483, 2.4, (1.51633, 64.14)),
        (11.667, 0.62, (1.90366, 31.32)),
        (4.172, 2.15, (1.62263, 58.16)),
        (-23.523, d9, None),
        (-4.173, 1.0, (1.497, 81.54)),  # 10
        (-6.653, d11, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.58, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7593167B2/example-6")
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
