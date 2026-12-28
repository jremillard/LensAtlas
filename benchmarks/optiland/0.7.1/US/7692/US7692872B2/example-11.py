"""US7692872B2/example-11: zoom lens, 9 elements, 5.13 to 49.36 mm, f/3.2 to 6.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.13, 3.2, 40.79, 0.18, 15.82, 2.78, 3.92),
    2: (8.88, 4.12, 23.625, 3.37, 11.68, 7.64, 3.62),
    3: (15.73, 4.84, 13.53, 8.37, 8.42, 11.28, 3.81),
    4: (28.05, 5.46, 7.74, 12.9, 5.46, 14.36, 3.66),
    5: (49.36, 6.03, 4.465, 16.11, 1.81, 16.57, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.81732e-06, -1.87037e-09, -1.5532e-10, 9.02677e-13),
    4: (9.661, -3.9328e-05, -2.00203e-07, 3.14929e-08, -3.33174e-10),
    5: (0.42, 1.01051e-05, 4.74267e-06, -3.60845e-07, 1.07778e-08),
    8: (-2.31, -3.40789e-04, -1.41899e-06, 4.66531e-08, -4.58829e-09),
    10: (1.136, -8.36807e-04, -1.43011e-05, -2.79474e-06, 1.19726e-07),
    11: (-2.974, 4.74908e-04, 2.49079e-05, -4.47656e-06, 5.01551e-07),
    15: (0.0, 6.9323e-05, -4.75813e-06, 0.0, 0.0),
    16: (0.0, 1.85197e-04, -6.73714e-06, 3.90176e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (24.015, 0.8, (2.0017, 20.64)),  # 1
        (16.974, 3.62, (1.7725, 49.6)),
        (-253.655, d3, None),
        (-243.002, 0.8, (1.83481, 42.71)),
        (7.12, 2.31, None),  # 5
        (544.958, 2.28, (1.92286, 20.88)),
        (-11.937, 0.8, (1.83481, 42.71)),
        (41.477, d8, None),
        (INF, 0.3, None),  # 9: stop
        (6.151, 2.4, (1.83215, 52.64)),  # 10
        (-35.853, 0.11, None),
        (5.789, 1.46, (1.497, 81.54)),
        (56.461, 0.72, (2.0033, 28.27)),
        (3.69, d14, None),
        (36.03, 3.21, (1.76802, 49.24)),  # 15
        (-13.321, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.4, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7692872B2/example-11")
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
