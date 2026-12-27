"""US8094382B2/table-5: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 6. Optiland 0.7.1.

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
    1: (5.0, 2.7, 15.185, 2.926, 3.196, 0.588376),
    2: (9.62, 3.8, 5.994, 8.326, 2.673, 0.586716),
    3: (19.42, 6.0, 0.956, 18.406, 1.606, 0.580271),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.71e-04, 2.171e-05, -3.441e-07, -2.859e-09),
    4: (0.0, -1.076e-03, 2.597e-05, -6.72e-07, 0.0),
    10: (0.0, -2.769e-03, -2.695e-04, -7.599e-05, 1.75e-06),
    11: (0.0, 1.583e-03, -5.542e-05, -1.187e-04, 1.074e-05),
    12: (0.0, 4.704e-04, -2.924e-05, 7.774e-07, 0.0),
    13: (0.0, 8.178e-04, -4.361e-05, 1.022e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (48.0, 0.7, (1.72, 50.3)),  # 1: stop
        (6.483, 2.133, None),
        (13.103, 1.0, (1.54358, 55.7)),
        (10.708, 0.2, None),
        (10.854, 1.5, (1.94595, 18)),  # 5
        (16.478, d6, None),
        (4.748, 1.8, (1.883, 40.8)),
        (-7.911, 0.6, (1.76182, 26.6)),
        (4.7, 0.55, None),
        (4.339, 1.1, (1.54358, 55.7)),  # 10
        (4.794, d11, None),
        (28.719, 1.8, (1.54358, 55.7)),
        (-13.69, d13, None),
        (INF, 0.35, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8094382B2/table-5")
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
