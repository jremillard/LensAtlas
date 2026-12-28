"""US8218242B2/example-2: zoom lens, 9 elements, 6.18 to 23.3 mm, f/2.79 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d17, d19
    1: (6.18, 2.79, 20.5184, 4.0172, 5.2351, 1.130368),
    2: (12.0, 3.98, 8.8276, 13.6062, 3.5878, 1.100631),
    3: (23.3, 6.13, 2.1085, 27.9646, 2.2742, 1.106694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 9e-05, -1e-07, 0.0, 0.0),
    2: (-0.0904, 7.2878e-05, 1.4518e-06, 0.0, 1.7916e-10),
    10: (0.0, -4.7969e-05, 0.0, -7.4668e-08, 0.0),
    13: (0.0, -5.0112e-04, -1.4933e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (38.0, 1.8, (1.8061, 40.77)),  # 1
        (8.1016, 4.9, None),
        (-100.137, 0.9, (1.72916, 54.66)),
        (28.0041, 0.2, None),
        (15.2655, 2.2, (1.808095, 22.76)),  # 5
        (69.4671, d6, None),
        (INF, 0.5, None),  # 7: stop
        (9.7056, 1.7, (1.49782, 82.52)),
        (170.1195, 0.2, None),
        (5.9598, 2.1, (1.6935, 53.22)),  # 10
        (36.256, 0.7, (1.68893, 31.16)),
        (4.5687, 1.2, None),
        (23.7051, 1.5, (1.49589, 82.24)),
        (369.7372, d14, None),
        (30.2543, 2.4, (1.603, 65.47)),  # 15
        (-17.5786, 0.8, (1.80518, 25.43)),
        (-28.2877, d17, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8218242B2/example-2")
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
