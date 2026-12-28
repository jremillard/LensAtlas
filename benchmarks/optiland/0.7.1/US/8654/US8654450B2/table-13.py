"""US8654450B2/table-13: zoom lens, 9 elements, 3.8 to 19 mm, f/1.8 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d17, d21
    1: (3.8, 1.8, 0.65, 14.2397, 6.0605, 3.3394),
    2: (11.4, 2.5337, 10.3651, 4.5246, 2.9765, 6.3933),
    3: (19.0, 2.8882, 13.7897, 1.1, 1.5, 7.8699),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0378, -1.8769e-05, -1.2055e-07, 3.7602e-09, -3.5628e-11),
    20: (9.592, -2.7118e-03, 2.9174e-05, 7.611e-06, -5.7194e-07),
    21: (-0.8993, 6.2694e-04, 1.2819e-04, 3.6054e-05, -1.1367e-06),
}  # fmt: skip


def rows(d8, d13, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (20.2159, 0.65, (1.8052, 25.4564)),  # 1
        (8.5749, 3.1022, None),
        (INF, 5.5, (1.9229, 20.8804)),
        (INF, 0.0, None),
        (INF, 5.5, (1.9229, 20.8804)),  # 5
        (INF, 0.1, None),
        (25.6673, 2.8074, (1.6226, 58.164)),
        (-14.5433, d8, None),
        (-20.9081, 0.65, (1.788, 47.4938)),
        (11.6354, 0.8023, None),  # 10
        (-1983.3472, 0.65, (1.618, 63.3959)),
        (7.3982, 1.5035, (1.9229, 20.8804)),
        (17.4359, d13, None),
        (INF, 0.35, None),  # 14: stop
        (9.3194, 2.619, (1.6237, 47.0507)),  # 15
        (-9.2643, 0.8, (1.9037, 31.315)),
        (433.215, d17, None),
        (4.8836, 3.5, (1.618, 63.3959)),
        (-46.7906, 0.8102, None),
        (-66.5138, 1.5, (1.817, 24.2)),  # 20
        (8.4994, d21, None),
        (INF, 2.12, (1.5168, 64.1983)),
        (INF, 1.7758, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8654450B2/table-13")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
