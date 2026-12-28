"""US10551617B2/example-5: zoom lens, 5 elements, 5 to 14.81 mm, f/3.31 to 5.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -65.361
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9
    1: (5.0, 3.31, 41.42, 13.24, 5.11),
    2: (10.01, 4.45, 21.325, 4.39, 8.95),
    3: (14.81, 5.54, 14.43, 1.51, 12.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.054, 6.55457e-04, 6.58358e-06, -2.46289e-07, 2.78647e-09),
    6: (-0.046, -8.80173e-05, -5.5879e-05, 1.71697e-05, -1.02603e-07),
    7: (25.043, -1.65043e-02, 5.74313e-03, -1.335e-03, 1.03147e-04),
    8: (-20.0, 2.70164e-04, -1.54152e-02, 2.73175e-03, -1.67175e-04),
    9: (0.0, 4.26655e-04, -1.52933e-04, 3.30331e-05, -1.04529e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (280.642, 1.1, (1.80625, 40.91)),  # 1
        (4.524, 1.42, None),
        (7.69, 3.73, (2.00069, 25.46)),
        (15.841, d4, None),
        (INF, -0.5, None),  # 5: stop
        (3.744, 4.0, (1.497, 81.54)),
        (-10.813, 0.5, (1.63387, 23.38)),
        (-12.855, 4.0, (1.68948, 31.02)),
        (400.588, d9, None),
        (INF, 0.5, (1.51633, 64.14)),  # 10
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10551617B2/example-5")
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
    lens.surfaces.add(index=len(table) + 1, radius=IMAGE_RADIUS)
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
    # From surface 9, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[8:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
