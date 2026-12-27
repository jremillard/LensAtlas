"""US8564888B2/embodiment-7: zoom lens, 7 elements, 4.526 to 12.878 mm, f/3.59 to 5.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11
    1: (4.526, 3.59, 36.391, 4.309, 1.296, 1.114),
    2: (7.64, 5.05, None, 2.213, 1.055, 3.457),
    3: (12.878, 5.131, None, 0.196, 4.311, 2.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-43.263, -1.24712e-02, 1.73364e-03, -6.78483e-05),
    2: (-13.143, 0.0, 0.0, 0.0),
    3: (11.728, -8.61588e-03, 1.31833e-03, 3.44649e-05),
    4: (-1.81, 1.4747e-02, 1.63827e-03, 1.52183e-04),
    5: (10.732, 1.76981e-02, -3.95829e-03, 3.18646e-04),
    7: (-0.652, 6.62402e-03, -8.64488e-03, -8.05063e-04),
    9: (3.404, -4.48263e-03, -5.81944e-03, -5.8617e-03),
    10: (0.0, 6.85162e-03, 5.94218e-04, 0.0),
    11: (1.002, 8.32696e-03, 6.31067e-04, -4.05088e-05),
    12: (-4.931, 0.0, 0.0, 0.0),
    13: (-3.651, -2.91002e-03, -8.23036e-05, -3.97711e-07),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-11.1356, 0.4975, (1.76802, 49.24)),  # 1
        (4.3635, 0.2782, (1.68086, 20.03)),
        (13.0403, d3, None),
        (2.4354, 1.1497, (1.6935, 53.21)),
        (-10.2972, 0.0965, None),  # 5
        (INF, 0.1122, None),  # 6: stop
        (6.9467, 0.6344, (1.76802, 49.24)),
        (-10.0264, 0.3871, (1.84666, 23.78)),
        (2.7369, d9, None),
        (-1593.9529, 0.4096, (1.58913, 61.14)),  # 10
        (7.2355, d11, None),
        (-7.0449, 1.0575, (1.92286, 20.88)),
        (-3.9192, 0.875, None),
        (INF, 0.3796, (1.51633, 64.14)),
        (INF, 0.4, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8564888B2/embodiment-7")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
