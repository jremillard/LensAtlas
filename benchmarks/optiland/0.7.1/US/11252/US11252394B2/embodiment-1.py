"""US11252394B2/embodiment-1: wide-angle lens, 11 elements, 5.57 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 5.57 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.782, 1.75, (2.001, 29.1)),  # 1
    (10.263, 7.49, None),
    (14.582, 0.95, (2.001, 29.1)),
    (8.736, 4.58, None),
    (-40.268, 1.0, (1.772, 50)),  # 5
    (18.947, 2.55, None),
    (19.251, 3.23, (1.68134, 31.9)),
    (-25.358, 0.5, None),
    (44.5, 0.8, (1.43875, 94.7)),
    (13.913, 4.0, None),  # 10
    (INF, 13.5, (1.51633, 64.1)),
    (INF, 1.5, None),
    (INF, 0.5, None),  # 13: stop
    (19.58, 3.29, (1.5231, 50.8)),
    (-11.282, 1.0, (1.95375, 32.3)),  # 15
    (-16.753, 1.01, None),
    (INF, 13.4, (1.51633, 64.1)),
    (INF, 1.56, None),
    (37.785, 1.46, (1.58313, 59.4)),
    (101.565, 0.1, None),  # 20
    (11.866, 4.98, (1.43875, 94.7)),
    (-18.915, 0.75, (2.0033, 28.3)),
    (19.599, 0.5, None),
    (19.286, 4.78, (1.43875, 94.7)),
    (-16.809, 13.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -4.90105e-05, -1.57449e-08, -1.85511e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11252394B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
