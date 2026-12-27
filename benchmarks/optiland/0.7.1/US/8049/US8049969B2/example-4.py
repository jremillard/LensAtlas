"""US8049969B2/example-4: zoom lens, 9 elements, 4.53 to 30.44 mm, f/2.9 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16, d18
    1: (4.53, 2.9, 42.095, 27.24, 1.45, 2.1, 1.73),
    2: (14.96, 4.91, None, 5.62, 5.24, 7.14, 4.74),
    3: (30.44, 5.91, None, 1.75, 16.31, 11.17, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.12592e-04, -4.30282e-06, 1.89043e-08, 0.0),
    2: (0.0, -1.37497e-04, 1.32943e-05, -2.00135e-07, -4.97722e-10),
    3: (0.0, -6.91922e-04, 5.32327e-06, -1.52923e-08, 0.0),
    4: (0.0, -6.3136e-04, 6.46909e-06, 0.0, 0.0),
    6: (0.0, -4.21342e-04, -2.71867e-06, -1.11765e-07, 0.0),
    7: (0.0, -2.53614e-05, -2.86488e-06, -6.13338e-08, 0.0),
    17: (0.0, -1.74846e-04, -9.02334e-07, 6.10496e-08, -1.95371e-09),
    18: (0.0, -1.0184e-04, -1.75332e-06, 8.58073e-08, -1.87037e-09),
}  # fmt: skip


def rows(d4, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-133.36, 0.69, (1.76802, 49.24)),  # 1
        (7.192, 3.1, None),
        (8.307, 2.0, (2.00179, 19.31)),
        (10.18, d4, None),
        (INF, 0.0, None),  # 5: stop
        (8.477, 1.8, (1.51633, 64.14)),
        (-86.437, 0.05, None),
        (30.0, 2.17, (1.497, 81.54)),
        (-18.06, 0.05, None),
        (8.91, 2.29, (1.85135, 40.1)),  # 10
        (-372.951, 0.5, (2.0033, 28.27)),
        (5.2, 1.0, None),
        (19.292, 1.3, (1.497, 81.54)),
        (3373.312, d14, None),
        (-11.798, 0.74, (1.497, 81.54)),  # 15
        (-22.991, d16, None),
        (80.176, 2.8, (1.7859, 44.2)),
        (-17.341, d18, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),  # 20
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8049969B2/example-4")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
