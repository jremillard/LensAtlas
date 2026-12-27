"""US8094382B2/table-9: zoom lens, 7 elements, 5 to 19.42 mm, f/2.6 to 6. Optiland 0.7.1.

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
    1: (5.0, 2.6, 14.737, 3.119, 2.98, 0.587441),
    2: (9.62, 3.7, 5.722, 8.385, 2.652, 0.586044),
    3: (19.42, 6.0, 0.949, 18.758, 1.601, 0.579158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.948e-05, 1.423e-05, -5.036e-07, 4.426e-09),
    4: (0.0, -7.445e-04, 2.971e-05, -1.599e-06, 0.0),
    5: (0.0, -5.205e-04, 7.716e-06, -7.044e-07, 0.0),
    6: (0.0, -1.796e-04, -1.107e-06, 0.0, 0.0),
    10: (0.0, -3.472e-03, -3.413e-04, -6.872e-05, 1.16e-06),
    11: (0.0, 7.712e-04, -1.059e-04, -1.065e-04, 1.082e-05),
    12: (0.0, 5.751e-04, -2.896e-05, 9.558e-07, 0.0),
    13: (0.0, 9.516e-04, -4.898e-05, 1.354e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (54.766, 0.7, (1.713, 53.9)),  # 1: stop
        (7.59, 1.586, None),
        (15.575, 1.0, (1.54358, 55.7)),
        (5.873, 0.514, None),
        (6.225, 2.1, (1.60641, 27.2)),  # 5
        (17.212, d6, None),
        (4.732, 2.0, (1.883, 40.8)),
        (-7.32, 0.5, (1.76182, 26.6)),
        (4.754, 0.55, None),
        (4.551, 1.1, (1.54358, 55.7)),  # 10
        (4.86, d11, None),
        (21.432, 1.8, (1.54358, 55.7)),
        (-15.612, d13, None),
        (INF, 0.35, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8094382B2/table-9")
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
