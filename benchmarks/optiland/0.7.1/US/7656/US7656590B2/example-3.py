"""US7656590B2/example-3: zoom lens, 7 elements, 8.02 to 22.64 mm, f/2.88 to 5.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13
    1: (8.02, 2.88, 30.86, 14.45, 1.49, 2.41, 3.79),
    2: (10.35, 3.36, 24.035, 10.94, 3.95, 3.02, 3.14),
    3: (13.4, 3.92, 18.77, 7.63, 7.76, 2.23, 2.65),
    4: (18.2, 4.76, 13.965, 4.43, 10.93, 3.17, 2.24),
    5: (22.64, 5.45, 11.335, 2.29, 13.79, 3.66, 2.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.687, 5.38597e-04, 4.61021e-06, -1.84142e-07, 2.94944e-09),
    2: (-2.81, 3.98204e-04, -4.78082e-06, 0.0, 0.0),
    3: (19.023, 2.584e-04, 6.91398e-06, -2.61693e-07, 3.3072e-09),
    5: (-0.334, -8.96571e-05, -3.54061e-05, 2.97005e-06, 0.0),
    6: (0.0, 6.29371e-04, -6.76395e-05, 7.12232e-06, -1.56331e-07),
    11: (0.0, 2.01335e-05, -1.19486e-05, 2.65168e-07, -3.91123e-09),
    13: (-1.321, 2.34507e-04, -5.97599e-06, 2.24954e-07, -1.9717e-09),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-14.249, 0.7, (1.58313, 59.38)),  # 1
        (23.234, 0.57, (1.63494, 23.22)),
        (86.974, d3, None),
        (INF, 0.0, None),  # 4: stop
        (5.042, 1.49, (1.83481, 42.71)),  # 5
        (-86.33, 0.15, None),
        (12.427, 1.02, (1.883, 40.76)),
        (509.464, 0.55, (1.80518, 25.42)),
        (3.426, d9, None),
        (25.791, 0.8, (1.52542, 55.78)),  # 10
        (20.006, d11, None),
        (35.484, 2.6, (1.52542, 55.78)),
        (-9.171, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7656590B2/example-3")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
