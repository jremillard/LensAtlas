"""US8411369B2/example-2: camera lens, 10 elements, 40 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 40 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    14: (-0.6037, 9.62328e-06, 9.25444e-09, 1.06569e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.64, 1.2, (1.62041, 60.29)),  # 1
    (14.6115, 4.088, None),
    (67.4515, 2.559, (1.7552, 27.51)),
    (-68.1015, 7.094, None),
    (29.5588, 4.303, (1.6228, 57.03)),  # 5
    (-24.8308, 0.174, None),
    (-48.5997, 1.2, (1.64769, 33.8)),
    (22.1617, 1.7, None),
    (INF, 3.05, None),  # 9: stop
    (-13.943, 1.2, (1.64769, 33.8)),  # 10
    (36.8604, 4.373, (1.7, 48.08)),
    (-22.4714, 0.1, None),
    (81.7598, 3.741, (1.62041, 60.29)),
    (-22.1829, 1.0, None),
    (-86.3137, 1.2, (1.58887, 61.15)),  # 15
    (26.6709, 1.973, None),
    (-92.6459, 1.2, (1.59551, 39.22)),
    (71.2964, 0.1, None),
    (43.7866, 4.727, (1.744, 44.79)),
    (-42.6411, 42.1, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8411369B2/example-2")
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
