"""US8094382B2/table-45: zoom lens, 7 elements, 5 to 19.41 mm, f/2.7 to 5.8. Optiland 0.7.1.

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
    1: (5.0, 2.7, 14.821, 3.911, 3.023, 0.589756),
    2: (9.62, 3.6, 5.621, 8.41, 3.112, 0.588682),
    3: (19.41, 5.8, 1.072, 18.818, 1.8, 0.587066),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.316e-03, -3.179e-05, 3.822e-07),
    4: (0.0, 1.163e-03, 4.664e-06, -9.154e-07),
    5: (0.0, -8.606e-04, 3.269e-05, -1.394e-06),
    6: (0.0, -9.417e-04, 6.23e-06, -4.551e-07),
    10: (0.0, 3.269e-03, -3.587e-05, -1.852e-05),
    11: (0.0, 6.755e-03, 2.505e-04, -1.878e-05),
    12: (0.0, 5.43e-05, -1.411e-05, -6.304e-07),
    13: (0.0, 3.553e-04, -3.169e-05, -1.58e-07),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (29.371, 0.7, (1.618, 63.4)),  # 1: stop
        (5.852, 1.8, None),
        (12.0, 1.0, (1.54358, 55.7)),
        (7.453, 0.46, None),
        (6.077, 2.0, (1.60641, 27.2)),  # 5
        (8.929, d6, None),
        (5.359, 1.9, (1.883, 40.8)),
        (-9.497, 0.5, (1.84666, 23.8)),
        (22.152, 0.4, None),
        (200.0, 0.9, (1.60641, 27.2)),  # 10
        (10.633, d11, None),
        (49.55, 1.8, (1.54358, 55.7)),
        (-14.133, d13, None),
        (INF, 0.35, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 55.7)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8094382B2/table-45")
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
