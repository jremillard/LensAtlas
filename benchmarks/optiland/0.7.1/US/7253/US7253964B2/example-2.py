"""US7253964B2/example-2: zoom lens, 11 elements, 6.3 to 26.88 mm, f/2.77 to 3.97. Optiland 0.7.1.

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
    1: (6.3, 2.77, 1.404, 15.366, 4.883, 2.5593, 0.609962),
    2: (11.98, 3.41, 8.577, 10.801, 9.535, 1.1192, 0.589982),
    3: (26.88, 3.97, 17.02, 5.671, 12.469, 1.684, 0.577883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.6476, 1e-10, 1.8979e-06, -3.8881e-08, 1e-16),
    14: (-6.3055, 1e-10, 2.2208e-06, -1.3775e-07, 1e-16),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (34.1194, 0.95, 1.7552),  # 1
        (21.333, 4.0, 1.497),
        (-84.5256, 0.1, None),
        (27.3623, 1.4, 1.804),
        (39.1831, d5, None),  # 5
        (-198.4493, 0.8, 1.816),
        (6.0301, 2.3, None),
        (-17.2496, 0.8, 1.72916),
        (23.9597, 0.1, None),
        (12.3105, 1.7, 1.84666),  # 10
        (-133.3487, d11, None),
        (INF, 0.4, None),  # 12: stop
        (6.171, 2.5, 1.51606),
        (-17.8808, 0.1, None),
        (6.6043, 2.4, 1.497),  # 15
        (-12.2878, 0.8, 1.801),
        (4.4511, 0.8, None),
        (16.55, 1.3, 1.72),
        (-107.2453, d19, None),
        (65.8729, 1.8, 1.83481),  # 20
        (-33.8068, d21, None),
        (INF, 1.65, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7253964B2/example-2")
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
