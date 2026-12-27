"""US9116335B2/example-4: zoom lens, 11 elements, 4.73 to 79.39 mm, f/3.29 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d18, d21
    1: (4.73, 3.29, 0.95, 22.0, 5.39, 5.25),
    2: (25.51, 4.68, 19.58, 3.81, 6.27, 12.92),
    3: (79.39, 6.08, 29.53, 0.7, 25.18, 2.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-46.8248, 9.60704e-05, 1.28596e-06, -3.56499e-08, 1.19549e-10, 6.58136e-13),
    7: (-0.440854, 4.30239e-04, 4.76441e-06, 2.85714e-07, 2.06561e-08, -6.12536e-10),
    12: (-0.254296, -1.2204e-04, 3.42432e-05, 1.02144e-06, -1.09929e-07, 2.40967e-08),
    17: (-0.365424, 1.43352e-03, -1.16264e-04, 7.55215e-06, -2.86315e-06, -9.08714e-07),
    18: (-75322.0, 7.9725e-04, -2.75252e-05, 1.2332e-05, -8.68427e-06, -1.26292e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (42.869, 0.6, (1.85478, 24.8)),  # 1
        (26.442, 2.95, (1.497, 81.5)),
        (160.46, 0.2, None),
        (30.623, 2.1, (1.6968, 55.5)),
        (158.033, d5, None),  # 5
        (-28.071, 0.6, (1.5311, 55.9)),
        (6.124, 4.39, None),
        (-67.086, 0.5, (1.72916, 54.7)),
        (21.276, 0.2, None),
        (10.719, 1.15, (1.92286, 18.9)),  # 10
        (16.641, d11, None),
        (3.665, 1.1, (1.55332, 71.7)),
        (4.258, 0.8, None),
        (INF, 0.0, None),  # 14: stop
        (5.816, 0.7, (1.8, 29.8)),  # 15
        (3.786, 0.4, None),
        (5.125, 1.1, (1.5311, 55.9)),
        (-315.545, d18, None),
        (29.872, 1.65, (1.7725, 49.6)),
        (-8.437, 0.3, (1.80518, 25.4)),  # 20
        (-63.726, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 3.26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9116335B2/example-4")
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
    # From surface 21, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[20:-1])
    )
print(json.dumps(out))
