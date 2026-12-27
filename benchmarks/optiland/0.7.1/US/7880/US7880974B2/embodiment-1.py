"""US7880974B2/embodiment-1: zoom lens, 6 elements, 4.3 to 21.5 mm, f/2.42 to 6.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.3, 2.42, 17.738, 3.672, 2.959),
    2: (9.6, 3.6, 5.804, 10.231, 2.446),
    3: (21.5, 6.22, 0.3, 22.799, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-10.2254, -1.56066e-05, 6.42187e-06, -1.06845e-07, 5.41283e-10),
    2: (-0.258984, -4.1713e-04, 3.01724e-05, -7.88384e-07, 8.908e-09),
    3: (1.53691, -4.06069e-04, 2.24365e-05, -5.97089e-07, 2.85929e-09),
    4: (15.2332, -3.27571e-04, 1.76667e-05, -4.47498e-07, 3.63841e-10),
    6: (0.758226, -1.63768e-03, -7.24417e-05, -6.04254e-07, -8.31043e-07),
    7: (-19.9931, -2.51021e-04, -3.27509e-05, -3.27582e-06, -3.59466e-07),
    11: (13.7067, 2.57947e-04, -3.59043e-05, 1.88656e-06, -4.07037e-08),
    12: (8.81362, 1.0661e-03, -3.49601e-05, 1.4187e-06, -1.61585e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-51.514, 1.05, (1.85135, 40.1)),  # 1
        (7.311, 1.85, None),
        (14.569, 1.8, (2.00178, 19.3)),
        (52.197, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.482, 1.65, (1.62263, 58.2)),
        (-21.626, 0.15, None),
        (9.266, 1.4, (1.816, 46.6)),
        (-13.371, 0.4, (1.69895, 30.1)),
        (3.594, d10, None),  # 10
        (27.271, 1.62, (1.6935, 53.2)),
        (-16.772, d12, None),
        (INF, 0.4, (1.51872, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51872, 64.2)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7880974B2/embodiment-1")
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
