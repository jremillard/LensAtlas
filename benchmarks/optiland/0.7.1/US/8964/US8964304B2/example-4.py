"""US8964304B2/example-4: zoom lens, 7 elements, 4.52 to 65.5 mm, f/3.18 to 6.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (4.52, 3.18, 1.21, 22.93, 4.62, 5.76),
    2: (7.64, 3.7, 5.01, 13.82, 6.32, 7.0),
    3: (32.11, 5.09, 23.37, 1.81, 9.99, 12.52),
    4: (65.5, 6.17, 31.51, 0.45, 21.46, 5.61),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    4: (0.0, 0.0, 0.0, 0.0, 1.93402e-06, 0.0, -2.15151e-08, 0.0, 7.90288e-11, 0.0, 0.0),
    5: (-0.612339, -2.05229e-04, 5.54156e-04, -1.17294e-04, 5.81813e-06, 0.0, 1.42003e-07, 0.0, -2.59431e-09, 0.0, 9.25837e-11),
    7: (0.509956, 0.0, -1.43755e-04, 0.0, 8.99152e-06, 0.0, -1.48617e-07, 0.0, 0.0, 0.0, 0.0),
    8: (-0.946213, 0.0, -7.91132e-05, 0.0, -2.68622e-05, 0.0, -3.8381e-06, 0.0, -2.25872e-06, 0.0, 0.0),
    9: (0.0, 0.0, -4.11085e-04, 0.0, 2.69388e-05, 0.0, -2.71779e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-3.56709, -1.3086e-04, 2.25243e-04, 0.0, -2.32025e-06, 0.0, 3.13733e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, -9.47252e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (30.468, 0.4, (2.04821, 21.4)),  # 1
        (19.463, 2.96, (1.883, 40.8)),
        (124.274, d3, None),
        (-40.878, 0.3, (1.72903, 54)),
        (5.355, 1.88, None),  # 5
        (7.935, 1.52, (2.00178, 19.3)),
        (10.87, d7, None),
        (4.846, 1.26, (1.55332, 71.7)),
        (-41.513, 0.73, None),
        (5.228, 0.5, (1.92286, 20.9)),  # 10
        (3.593, 0.6, None),
        (INF, d12, None),  # 12: stop
        (11.302, 1.33, (1.55332, 71.7)),
        (224.664, d14, None),
        (INF, 0.5, (1.51633, 64.1)),  # 15
        (INF, 0.52, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8964304B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
print(json.dumps(out))
