"""US8767312B2/example-2: zoom lens, 10 elements, 5.41 to 52.1 mm, f/3.92 to 6.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d16, d18
    1: (5.41, 3.918, 0.361, 15.968, 7.004, 3.086),
    2: (16.79, 5.239, 5.729, 5.82, 6.14, 9.769),
    3: (52.1, 6.027, 11.848, 0.8, 14.768, 5.005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.0554e-05, 1.98219e-09, -1.16761e-09, 1.19838e-11),
    8: (1.028, -1.31693e-03, 3.9338e-05, -1.05662e-06, 0.0),
    9: (-1.206, -7.82471e-04, 4.29259e-05, -7.87816e-07, 0.0),
    12: (0.0, -7.35163e-04, 2.89169e-05, 0.0, 0.0),
    13: (0.0, 2.35783e-04, 3.97826e-05, -2.4848e-06, 4.25092e-07),
    17: (0.0, -1.26342e-04, 2.8527e-06, -3.03124e-07, 0.0),
    18: (-4.196, -7.68705e-06, -2.9593e-06, -1.99269e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (14.0382, 0.6899, (1.94595, 17.98)),  # 1
        (10.6023, 0.3665, (1.63387, 23.38)),
        (11.5697, 2.8624, (1.6779, 55.34)),
        (-75793.8403, d4, None),
        (93.9163, 0.6363, (1.883, 40.76)),  # 5
        (5.1552, 2.1734, None),
        (-41.1036, 0.6274, (1.7432, 49.34)),
        (8.9549, 0.4048, None),
        (6.7108, 1.1933, (1.6298, 19.2)),
        (54.8892, d10, None),  # 10
        (INF, -0.35, None),  # 11: stop
        (5.591, 1.1695, (1.51633, 64.14)),
        (-13.7671, 0.1, None),
        (4.4565, 1.4788, (1.6779, 50.72)),
        (15.3688, 0.3944, (2.0033, 28.27)),  # 15
        (3.3863, d16, None),
        (12.2879, 2.0078, (1.497, 81.54)),
        (-595.0683, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.501, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8767312B2/example-2")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
