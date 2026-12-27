"""US9116335B2/example-2: zoom lens, 11 elements, 4.94 to 78.8 mm, f/3.51 to 6.08. Optiland 0.7.1.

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
    1: (4.94, 3.51, 0.65, 22.0, 5.39, 5.25),
    2: (27.92, 5.15, 19.28, 3.81, 4.85, 14.33),
    3: (78.8, 6.08, 29.23, 0.7, 22.54, 4.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-237.254, 9.89982e-05, -3.45844e-07, -1.61877e-08, 6.42112e-11, 7.73097e-13),
    7: (-0.00994846, 3.05312e-04, -3.94194e-06, 3.79377e-07, 7.12792e-10, -2.08402e-10),
    12: (-0.119416, -3.75959e-04, 1.11166e-05, -2.50759e-06, 3.68639e-07, 1.92398e-08),
    17: (-0.782984, 5.96118e-04, -1.35936e-04, 9.40146e-06, -1.46695e-06, -1.29864e-06),
    18: (-124244.0, -2.11789e-04, 2.58967e-06, 7.82902e-06, -8.76763e-06, 5.50743e-08),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (36.769, 0.6, (1.85478, 24.8)),  # 1
        (24.756, 2.65, (1.497, 81.5)),
        (113.872, 0.2, None),
        (33.575, 1.9, (1.6968, 55.5)),
        (199.347, d5, None),  # 5
        (-53.794, 0.6, (1.5311, 55.9)),
        (6.374, 4.39, None),
        (-40.478, 0.5, (1.72916, 54.7)),
        (16.817, 0.2, None),
        (10.458, 1.15, (1.92286, 18.9)),  # 10
        (18.086, d11, None),
        (4.316, 1.1, (1.55332, 71.7)),
        (8.995, 0.5, None),
        (INF, 0.0, None),  # 14: stop
        (6.58, 0.7, (1.8, 29.8)),  # 15
        (3.91, 0.4, None),
        (7.879, 1.1, (1.5311, 55.9)),
        (-287.147, d18, None),
        (24.71, 1.3, (1.7725, 49.6)),
        (-15.363, 0.3, (1.80518, 25.4)),  # 20
        (-151.119, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 3.49, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9116335B2/example-2")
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
