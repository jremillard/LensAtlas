"""US10042144B2/embodiment-3: zoom lens, 8 elements, 11.33 to 21.57 mm, f/4.12 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (11.33, 4.12, 50.2, 13.32, 7.3, 6.54),
    2: (16.52, 4.95, 39.47, 4.99, 7.05, 10.65),
    3: (21.57, 5.78, 32.23, 0.8, 6.65, 14.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.64155, 4.73916e-05, 1.62737e-07, 1.40008e-09, -1.87105e-12),
    7: (0.0, -1.54189e-04, 1.13336e-06, -2.45846e-07, 5.69124e-09),
    15: (1.24378, -1.46625e-05, 3.23782e-06, -8.79992e-08, 2.0156e-09),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (23.655, 1.5, (1.816, 46.6)),  # 1
        (13.38, 5.85, None),
        (28.657, 1.5, (1.81, 41)),
        (10.44, 4.21, None),
        (13.448, 3.5, (1.92286, 20.9)),  # 5
        (18.945, d6, None),
        (20.125, 2.9, (1.81, 41)),
        (-11.173, 0.8, (1.80518, 25.4)),
        (89.402, 1.2, None),
        (INF, 1.12, None),  # 10: stop
        (-130.308, 1.9, (1.55332, 71.7)),
        (-11.116, d12, None),
        (-22.517, 1.95, (1.48749, 70.2)),
        (-12.668, 2.16, None),
        (-10.792, 1.05, (1.73077, 40.5)),  # 15
        (-25.626, d16, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10042144B2/embodiment-3")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
