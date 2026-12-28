"""US7952813B2/table-3: zoom lens, 6 elements, 6.43 to 19.3 mm, f/3.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (6.43, 3.1, 12.49, 4.52, 2.5),
    2: (10.85, 4.1, 5.24, 8.93, 1.9),
    3: (19.3, 5.8, 0.12, 15.85, 1.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.1231e-04, -6.2884e-06, -9.3388e-07, 6.6233e-08),
    4: (0.0, -1.7472e-04, -3.2203e-05, 7.4467e-07, 2.2567e-08),
    8: (0.0, -9.7557e-04, 4.3457e-05, -1.461e-04, 2.2044e-05),
    9: (0.0, 2.7062e-03, 4.2798e-04, -1.9849e-04, 3.6073e-05),
    10: (0.0, -4.1052e-05, -3.336e-06, 4.1743e-06, -1.2454e-07),
    11: (0.0, 7.3675e-04, -1.472e-04, 1.1081e-05, -2.6831e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (27.09, 0.71, (1.7725, 49.6)),  # 1: stop
        (5.7, 1.5, None),
        (8.681, 1.6, (1.60641, 27.2)),
        (20.781, d4, None),
        (4.702, 1.66, (1.883, 40.8)),  # 5
        (-10.135, 0.5, (1.76182, 26.5)),
        (13.493, 0.33, None),
        (8.924, 0.7, (1.632, 23)),
        (3.757, d9, None),
        (24.361, 2.02, (1.54358, 55.7)),  # 10
        (-14.349, d11, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.603178, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7952813B2/table-3")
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
