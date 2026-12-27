"""US8149515B2/example-3: zoom lens, 12 elements, 6.41 to 122.84 mm, f/3.11 to 6.47. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d11, d13, d22, d25
    1: (6.41, 3.11, 0.62, 26.5, 15.43, 4.91, 2.57),
    2: (16.54, 3.86, 10.95, 12.02, 6.19, 7.55, 9.16),
    3: (122.84, 6.47, 27.64, 0.75, 1.3, 19.22, 2.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.760271, -2.14965e-05, -8.27907e-08, -1.85857e-09, 2.38955e-11),
    14: (-0.381331, -6.18891e-05, -6.15089e-07, -1.05099e-08, 0.0),
    19: (-0.353354, -4.79216e-05, 2.24978e-08, 1.0387e-08, 7.88194e-11),
    23: (-1.63549, -1.48372e-05, -3.23057e-08, 6.95691e-09, -1.44518e-10),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (69.849, 1.23, (1.84666, 23.8)),  # 1
        (35.896, 7.12, (1.497, 81.5)),
        (-264.127, 0.05, None),
        (31.08, 4.18, (1.7725, 49.6)),
        (97.197, d5, None),  # 5
        (48.513, 0.72, (1.883, 40.8)),
        (10.385, 4.13, None),
        (-20.09, 0.56, (1.7725, 49.6)),
        (19.881, 0.01, None),
        (13.218, 2.0, (2.14352, 17.8)),  # 10
        (30.0, d11, None),
        (INF, 8.71, (1.834, 37.2)),
        (INF, d13, None),
        (7.947, 3.29, (1.58913, 61.1)),
        (-48.57, 0.05, None),  # 15
        (71.006, 0.72, (1.7495, 35.3)),
        (9.442, 1.99, None),
        (INF, 3.61, None),  # 18: stop
        (10.385, 3.7, (1.4565, 90.3)),
        (-67.109, 5.94, None),  # 20
        (-7.573, 0.55, (1.58913, 61.1)),
        (-48.018, d22, None),
        (24.19, 4.2, (1.6935, 53.2)),
        (-12.383, 0.61, (1.84666, 23.8)),
        (-20.531, d25, None),  # 25
        (INF, 0.32, (1.54427, 70.6)),
        (INF, 0.51, (1.494, 75)),
        (INF, 0.41, None),
        (INF, 0.51, (1.49831, 65.1)),
        (INF, 0.11, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8149515B2/example-3")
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
