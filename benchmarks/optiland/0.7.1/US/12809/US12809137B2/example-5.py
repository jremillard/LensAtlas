"""US12809137B2/example-5: zoom lens, 8 elements, 12.36 to 25.95 mm, f/5.11 to 6.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d13, d15, d17
    1: (12.36, 5.11, 25.21, 14.14, 1.36, 17.13),
    2: (17.48, 5.76, 13.22, 11.77, 3.77, 21.69),
    3: (25.95, 6.72, 3.05, 9.97, 10.55, 22.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.6033378e-05, -2.1999331e-07, 4.8822084e-10, -1.0589209e-12, 1.4071535e-15),
    4: (0.0, 6.6795711e-06, -3.6427945e-07, -3.2165712e-10, -5.4220809e-12, 3.9724374e-15),
    7: (0.0, 1.4050995e-05, 7.4115657e-07, -1.7581017e-08, 8.7649421e-10, 0.0),
    8: (0.0, 5.6135431e-05, 4.2733355e-07, 1.2037813e-08, 3.1110738e-10, 0.0),
    16: (0.0, 3.9122941e-05, 1.0989111e-06, -3.8622431e-08, 4.6690187e-10, -2.4619952e-12),
    17: (0.0, 1.1591373e-04, 6.0773125e-07, -1.3493986e-08, 1.0966094e-10, -4.8517534e-13),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (41.9272, 0.9998, (1.755, 52.32)),  # 1
        (15.0602, 7.021, None),
        (254.7104, 2.5, (1.54436, 56.03)),
        (13.8159, 1.7827, None),
        (21.8371, 2.309, (1.95906, 17.47)),  # 5
        (33.4734, d6, None),
        (10.3948, 1.6036, (1.66121, 20.35)),
        (18.2077, 1.2913, None),
        (34.1509, 0.4938, (2.00272, 19.32)),
        (11.8031, 0.3508, None),  # 10
        (18.4388, 2.0135, (1.72916, 54.68)),
        (-29.0621, 3.1669, None),
        (INF, d13, None),  # 13: stop
        (77.0127, 3.2501, (1.43875, 94.66)),
        (-15.6899, d15, None),  # 15
        (-25.2836, 3.0, (1.54436, 56.03)),
        (-264.3575, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-5")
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
