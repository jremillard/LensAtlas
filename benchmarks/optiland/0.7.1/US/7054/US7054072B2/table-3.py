"""US7054072B2/table-3: zoom lens, 6 elements, 4.98 to 13.46 mm, f/3.2 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d11
    1: (4.98, 3.2, 9.186, 6.086),
    2: (8.23, 4.0, 3.9, 8.625),
    3: (13.46, 5.4, 0.741, 12.781),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.4886, 7.311e-03, -4.7308e-04, 3.2016e-05, -1.0426e-06),
    5: (-1.0, -7.4662e-05, 1.8056e-04, -2.9815e-05, -7.4888e-06),
    6: (16.4777, -5.4804e-04, 2.8592e-04, -9.7459e-05, -9.7829e-07),
    11: (8.00044, 2.0569e-03, 3.8219e-04, -6.9746e-05, 2.8466e-05),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (47.866, 1.0, (1.80025, 40.8)),  # 1: stop
        (3.675, 1.54, None),
        (6.652, 1.289, (1.84666, 23.785)),
        (15.106, d4, None),
        (4.059, 1.264, (1.56627, 71.32)),  # 5
        (-33.691, 0.212, None),
        (4.176, 0.96, (1.62041, 60.344)),
        (9.893, 0.4, (2.08165, 30.288)),
        (3.221, 0.59, None),
        (65.849, 0.904, (1.67407, 55)),  # 10
        (-11.371, d11, None),
        (INF, 0.591, (1.5, 64)),
        (INF, 1.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7054072B2/table-3")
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
print(json.dumps(out))
