"""US8094382B2/table-21: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 15.481, 3.249, 2.941, 0.590087),
    2: (9.62, 3.7, 6.085, 8.415, 2.61, 0.591854),
    3: (19.42, 5.9, 1.0, 18.454, 1.813, 0.592979),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.006e-03, -2.516e-05, 3.418e-07, -3.173e-09),
    4: (0.0, 3.805e-04, 3.17e-05, -1.575e-06, 0.0),
    5: (0.0, -9.179e-04, 4.467e-05, -1.329e-06, 1.286e-09),
    6: (0.0, -6.248e-04, 2.167e-05, -6.199e-07, 0.0),
    10: (0.0, -2.206e-03, -2.499e-04, -7.006e-05, 1.612e-07),
    11: (0.0, 2.396e-03, -6.754e-07, -9.791e-05, 7.753e-06),
    12: (0.0, 4.901e-04, -2.937e-05, 1.214e-06, 0.0),
    13: (0.0, 9.244e-04, -4.765e-05, 1.605e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (63.734, 0.7, (1.64, 60.2)),  # 1: stop
        (9.26, 0.953, None),
        (16.0, 0.9, (1.54358, 55.7)),
        (5.982, 1.147, None),
        (6.38, 2.2, (1.60641, 27.2)),  # 5
        (11.603, d6, None),
        (4.771, 2.0, (1.883, 40.8)),
        (-7.508, 0.5, (1.74077, 27.8)),
        (4.174, 0.218, None),
        (4.126, 1.1, (1.54358, 55.7)),  # 10
        (5.03, d11, None),
        (19.891, 1.8, (1.54358, 55.7)),
        (-14.999, d13, None),
        (INF, 0.35, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8094382B2/table-21")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
