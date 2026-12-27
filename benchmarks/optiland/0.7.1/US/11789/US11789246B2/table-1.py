"""US11789246B2/table-1: zoom lens, 11 elements, 9.38 to 24.48 mm, f/1.86 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d15, d17, d20, d24
    1: (9.38, 1.86, 33.914, 5.468, 2.72, 7.218, 5.249, 1.142386),
    2: (15.16, 2.33, 17.462, 0.952, 6.227, 10.816, 5.311, 1.143082),
    3: (24.48, 2.9, 4.411, 0.952, 12.032, 15.831, 4.783, 1.142766),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.92, 1.335e-05, 8.097e-09, 5.896e-11, 2.535e-14),
    4: (0.0, 1.121e-05, 1.506e-08, -5.526e-11, 1.418e-13),
    8: (-2.684, 3.167e-05, -4.932e-08, 0.0, 0.0),
    9: (0.0, 1.468e-05, -1.809e-08, 0.0, 0.0),
    15: (0.0, -9.348e-06, -3.608e-08, -7.025e-10, -7.408e-12),
    17: (0.0, 2.161e-05, 5.468e-08, -1.462e-09, 1.043e-11),
}  # fmt: skip


def rows(d6, d7, d15, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (96.674, 1.904, (1.6935, 53.2)),  # 1
        (13.289, 12.865, None),
        (-47.357, 1.36, (1.5135, 63.6)),
        (53.421, 0.324, None),
        (33.783, 3.264, (2.0007, 25.5)),  # 5
        (104.441, d6, None),
        (INF, d7, None),  # 7: stop
        (19.091, 4.352, (1.7433, 49.3)),
        (-91.087, 1.708, None),
        (26.607, 2.856, (1.5932, 67.9)),  # 10
        (-194.792, 0.952, (1.738, 32.3)),
        (12.643, 4.77, None),
        (28.917, 0.952, (1.7283, 28.4)),
        (18.811, 4.488, (1.4971, 81.5)),
        (-21.776, d15, None),  # 15
        (123.288, 1.088, (1.6935, 53.2)),
        (25.904, d17, None),
        (43.481, 4.76, (1.804, 46.6)),
        (-68.266, 1.088, (1.7283, 28.4)),
        (-101.267, d20, None),  # 20
        (INF, 0.9, (1.5168, 63.9)),
        (INF, 1.5, None),
        (INF, 1.0, (1.5168, 63.9)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11789246B2/table-1")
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
