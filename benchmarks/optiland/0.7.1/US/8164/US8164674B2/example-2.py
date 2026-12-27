"""US8164674B2/example-2: zoom lens, 9 elements, 5.042 to 48.597 mm, f/2.66 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.04248, 2.65542, 40.35, 0.3, 13.5583, 2.4981, 3.32887, 0.38657),
    2: (15.62724, 4.67023, None, 7.09563, 6.45549, 13.16957, 1.02939, 0.41629),
    3: (48.59655, 6.0, None, 17.5555, 0.97647, 18.98645, 1.17246, 0.44186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.7132e-05, 4.4733e-07, 1.5703e-11, 0.0, 0.0),
    3: (0.0, 4.9319e-06, -6.6642e-08, -3.1944e-10, 4.7054e-14, 0.0),
    4: (0.0, -1.3518e-04, 1.993e-06, -2.7242e-08, 1.0017e-10, -2.687e-13),
    5: (0.0, 1.3274e-04, -1.9445e-06, 7.4692e-07, -1.8659e-08, -2.6362e-10),
    8: (0.0, -4.0904e-04, -1.6552e-06, -3.2443e-07, 2.0395e-08, -4.0672e-10),
    10: (0.0, -4.0203e-04, 8.3604e-05, -3.0703e-06, 1.6765e-09, 6.5791e-08),
    11: (0.0, 1.1493e-03, 1.6702e-04, 1.615e-07, -1.7725e-06, 3.4641e-07),
    15: (2.2323, 1.1897e-04, -1.305e-06, -6.0952e-08, 0.0, 0.0),
    16: (-1.4366, 4.9634e-04, -3.0197e-05, 4.7407e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (37.6256, 3.8459, (1.7432, 49.34)),  # 1
        (-24.3421, 0.1175, (1.63387, 23.38)),
        (-160.751, d3, None),
        (443.0467, 0.8, (1.85135, 40.1)),
        (6.3421, 2.9963, None),  # 5
        (-99.7376, 1.3794, (1.94595, 17.98)),
        (-13.5019, 0.7, (1.7432, 49.34)),
        (96.0909, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.7283, 2.4785, (1.59201, 67.02)),  # 10
        (-24.4763, 0.101, None),
        (6.6975, 1.7002, (1.497, 81.54)),
        (-8.0759, 0.5676, (1.62004, 36.26)),
        (3.3152, d14, None),
        (22.6097, 2.8426, (1.52542, 55.78)),  # 15
        (-14.3688, d16, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8164674B2/example-2")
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
