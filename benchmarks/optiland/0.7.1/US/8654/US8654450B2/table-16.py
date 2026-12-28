"""US8654450B2/table-16: zoom lens, 9 elements, 3.8 to 19 mm, f/1.8 to 2.89. Optiland 0.7.1.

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
    1: (3.8, 1.8, 0.65, 13.128, 4.5474, 3.4124),
    2: (11.4, 2.5337, 9.2008, 4.5771, 1.9597, 6.0),
    3: (19.0, 2.8882, 12.678, 1.1, 1.5, 6.4598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.208, -1.7649e-05, -1.9219e-07, 4.4435e-09, -4.2123e-11),
    20: (10.0, -2.7869e-03, 1.6765e-04, -9.2097e-06, -2.0809e-07),
    21: (1.9975, 1.1442e-03, 3.4641e-04, 2.7654e-05, -6.634e-07),
}  # fmt: skip


def rows(d8, d13, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (18.145, 0.65, (1.8467, 23.7848)),  # 1
        (8.9801, 2.9078, None),
        (INF, 5.5, (1.9229, 20.8804)),
        (INF, 0.0, None),
        (INF, 5.5, (1.9229, 20.8804)),  # 5
        (INF, 0.1, None),
        (21.2377, 2.6221, (1.6465, 58.6331)),
        (-16.0227, d8, None),
        (-19.3759, 0.65, (1.883, 40.8054)),
        (10.9427, 0.8608, None),  # 10
        (-66.5819, 0.65, (1.618, 63.3959)),
        (7.0727, 1.5623, (1.9229, 20.8804)),
        (21.5794, d13, None),
        (INF, 0.35, None),  # 14: stop
        (8.7878, 2.6775, (1.6465, 47.2777)),  # 15
        (-8.235, 0.8, (1.9037, 31.315)),
        (-778.8869, d17, None),
        (4.4946, 3.0677, (1.6152, 63.5041)),
        (-72.2204, 0.8777, None),
        (-45.2213, 0.9468, (1.817, 24.2)),  # 20
        (7.993, d21, None),
        (INF, 2.12, (1.5168, 64.1983)),
        (INF, 1.4195, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8654450B2/table-16")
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
