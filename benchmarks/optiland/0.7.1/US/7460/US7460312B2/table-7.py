"""US7460312B2/table-7: zoom lens, 7 elements, 8.12 to 23.02 mm, f/2.9 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d13, d17
    1: (8.12, 2.9, 14.96, 5.52, 3.09, 0.587711),
    2: (13.7, 3.9, 6.87, 11.76, 2.2, 0.579795),
    3: (23.02, 5.4, 1.79, 20.48, 1.31, 0.56309),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.1458e-05, 2.043e-07, 6.1933e-08, 4.9275e-10),
    4: (0.0, -1.8095e-04, -6.7584e-09, 3.9165e-08, 9.7421e-11),
    6: (0.0, -4.1348e-04, 7.8463e-06, -9.5203e-07, 0.0),
    7: (0.0, 1.1547e-04, 7.61e-06, -6.7718e-07, 0.0),
    11: (0.0, -1.094e-04, 4.3541e-06, -7.6808e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-730.05, 0.7, (1.883, 40.8)),  # 1
        (8.246, 2.0, None),
        (19.896, 1.85, (1.83291, 24.1)),
        (-197.743, d4, None),
        (INF, 0.6, None),  # 5: stop
        (6.67, 1.85, (1.58636, 60.9)),
        (-22.738, 0.1, None),
        (8.909, 1.66, (1.7725, 49.6)),
        (-14.324, 1.44, (1.8061, 33.3)),
        (4.142, d10, None),  # 10
        (35.862, 2.4, (1.688, 55.8)),
        (-13.998, 0.9, (1.6727, 32.1)),
        (-22.118, d13, None),
        (INF, 0.9, (1.51633, 64.1)),
        (INF, 0.51, None),  # 15
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7460312B2/table-7")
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
