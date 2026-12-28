"""US8203795B2/table-10: camera lens, 12 elements, 59.3 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 59.3 / 2.86

ASPHERES = {  # surface: conic constant, A4, A6
    4: (0.0, -1.4452e-06, -2.54447e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.558, 1.1, (1.84666, 23.8)),  # 1
    (24.298, 6.0, (1.6178, 63.4)),
    (-177.589, 0.1, None),
    (29.064, 3.85, (1.73968, 49)),
    (965.867, 2.0, None),  # 5
    (INF, 1.0, (1.56883, 56)),
    (18.094, 3.22, None),
    (-70.118, 1.0, (1.5168, 64.2)),
    (17.623, 2.9, (1.84666, 23.8)),
    (31.254, 10.94, None),  # 10
    (45.769, 1.39, (1.84666, 23.8)),
    (68.03, 0.98, None),
    (134.285, 1.78, (1.497, 81.6)),
    (-134.285, 1.5, None),
    (INF, 22.0052, None),  # 15: stop
    (-244.231, 1.0, (1.84666, 23.8)),
    (37.427, 5.22, (1.6968, 55.5)),
    (-47.2, 0.1, None),
    (54.936, 3.6, (1.7725, 49.6)),
    (-295.683, 11.7148, None),  # 20
    (-72.217, 1.5, (1.48749, 70.4)),
    (72.217, 19.3, None),
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8203795B2/table-10")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
