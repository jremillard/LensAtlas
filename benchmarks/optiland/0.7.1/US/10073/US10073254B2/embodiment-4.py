"""US10073254B2/embodiment-4: zoom lens, 15 elements, 4.43 to 6.47 mm, f/3.51 to 3.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d21, d23, d26, d30
    1: (4.43, 3.51, 0.45, 29.2, 0.74, 1.74, 2.55, 5.71),
    2: (11.17, 4.49, 9.04, 14.93, 1.53, 1.49, 4.94, 12.25),
    3: (209.97, 8.33, 34.42, 0.98, 4.09, 1.96, 25.21, 1.25),
    4: (88.57, 5.7, 31.69, 2.69, 3.84, 2.66, 8.1, 17.44),
    5: (6.47, 3.91, 2.82, 21.58, 1.02, 1.71, 3.36, 8.04),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.154711, -5.40365e-04, 1.58409e-05, -2.38593e-07),
    14: (0.0, -8.53382e-04, 6.02061e-05, -1.419e-06),
    19: (0.0, -1.1271e-03, 1.26093e-04, -1.24189e-06),
    20: (0.0, -6.20186e-04, 7.20951e-05, 0.0),
    24: (0.0, -9.91428e-05, 3.26813e-06, -1.21494e-08),
    27: (-1.09302, 3.17431e-07, -3.55563e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d21, d23, d26, d30):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (55.708, 0.9, (1.91082, 35.3)),  # 1
        (27.826, 4.1, (1.497, 81.5)),
        (-427.985, 0.05, None),
        (27.897, 3.35, (1.59282, 68.6)),
        (220.238, d5, None),  # 5
        (214.663, 0.45, (1.83481, 42.7)),
        (6.063, 3.39, None),
        (-20.442, 0.35, (1.804, 46.6)),
        (20.442, 0.05, None),
        (12.272, 1.68, (1.92286, 18.9)),  # 10
        (105.896, d11, None),
        (INF, -0.6, None),
        (7.218, 1.97, (1.4971, 81.6)),
        (59.784, 1.34, None),
        (INF, 0.76, None),  # 15: stop
        (7.739, 1.0, (1.48749, 70.2)),
        (10.858, 0.3, (1.91082, 35.3)),
        (5.424, 0.35, None),
        (7.295, 1.8, (1.4971, 81.6)),
        (-100.957, 0.1, None),  # 20
        (INF, d21, None),
        (68.509, 0.8, (1.48749, 70.2)),
        (-67.699, d23, None),
        (-15.63, 0.4, (1.48749, 70.2)),
        (4.27, 1.2, (1.51742, 52.4)),  # 25
        (15.351, d26, None),
        (16.274, 3.5, (1.5316, 55.8)),
        (-12.83, 0.05, None),
        (-13.838, 0.5, (1.95906, 17.5)),
        (-20.516, d30, None),  # 30
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10073254B2/embodiment-4")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
print(json.dumps(out))
