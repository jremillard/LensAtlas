"""US7253964B2/example-3: zoom lens, 11 elements, 7.5 to 66.53 mm, f/2.61 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d21, d25
    1: (7.5, 2.61, 1.7063, 26.2279, 6.3952, 2.0482, 1.631213),
    2: (22.22, 3.54, 16.833, 13.0031, 14.5234, 0.4746, 1.631213),
    3: (37.5, 3.81, 23.8501, 7.869, 16.1915, 1.3436, 1.631166),
    4: (66.53, 4.84, 26.656, 1.6326, 23.6761, 2.1096, 1.630972),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.6964, 3.7325e-11, 1.1548e-06, -4.0399e-09, 5.51999e-18),
    14: (-11.8985, 3.7325e-11, 1.423e-06, -2.1841e-08, 5.1999e-18),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (45.2848, 1.0, 1.84666),  # 1
        (31.9444, 6.3, 1.497),
        (-134.5167, 0.1, None),
        (31.8511, 1.9, 1.757),
        (43.7941, d5, None),  # 5
        (-1314.022, 1.0, 1.816),
        (8.3694, 3.19, None),
        (-20.07, 1.0, 1.755),
        (61.8785, 0.15, None),
        (19.536, 2.2, 1.84666),  # 10
        (-102.5759, d11, None),
        (INF, 0.5, None),  # 12: stop
        (8.3333, 3.2, 1.58913),
        (-32.4601, 0.1, None),
        (14.7517, 3.5, 1.603),  # 15
        (-12.7614, 1.1, 1.801),
        (6.0825, 1.0, None),
        (13.3827, 1.8056, 1.66672),
        (104.4609, d19, None),
        (83.3333, 2.2222, 1.72916),  # 20
        (-35.958, d21, None),
        (INF, 2.0, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7253964B2/example-3")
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
            material=IdealMaterial(glass) if glass else "air",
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
