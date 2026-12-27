"""US8094382B2/table-17: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9. Optiland 0.7.1.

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
    1: (5.0, 2.7, 15.069, 3.25, 3.016, 0.591041),
    2: (9.62, 3.7, 5.813, 8.539, 2.675, 0.590025),
    3: (19.42, 5.9, 0.816, 18.882, 1.811, 0.589124),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.106e-04, 2.22e-05, -6.5e-07, 2.771e-09),
    4: (0.0, -1.331e-03, 3.417e-05, -1.472e-06, 0.0),
    5: (0.0, -7.254e-04, 4.135e-06, -3.974e-07, 0.0),
    6: (0.0, -2.969e-04, -5.746e-06, 0.0, 0.0),
    10: (0.0, -2.886e-03, -3.329e-04, -5.819e-05, 1.04e-06),
    11: (0.0, 1.352e-03, -1.541e-04, -8.629e-05, 8.181e-06),
    12: (0.0, 5.95e-04, -2.604e-05, 7.132e-07, 0.0),
    13: (0.0, 1.002e-03, -4.48e-05, 1.043e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (38.097, 0.7, (1.713, 53.9)),  # 1: stop
        (6.308, 1.686, None),
        (11.905, 0.9, (1.54358, 55.7)),
        (6.168, 0.414, None),
        (6.919, 2.2, (1.60641, 27.2)),  # 5
        (21.635, d6, None),
        (4.823, 2.0, (1.883, 40.8)),
        (-7.571, 0.5, (1.76182, 26.6)),
        (4.962, 0.55, None),
        (4.472, 1.1, (1.54358, 55.7)),  # 10
        (4.612, d11, None),
        (23.13, 1.8, (1.54358, 55.7)),
        (-15.213, d13, None),
        (INF, 0.35, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8094382B2/table-17")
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
