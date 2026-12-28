"""US9001440B2/embodiment-1: camera lens, 10 elements, 59.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 59.98 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6
    13: (0.0, 1.153e-05, 1.789e-08),
    15: (0.0, 2.341e-06, -1.22e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (307.298, 1.3, (1.6393, 44.9)),  # 1
    (26.439, 2.7, None),
    (26.256, 5.71, (1.788, 47.5)),
    (-122.512, 0.2, None),
    (27.689, 3.9, (1.8042, 46.5)),  # 5
    (61.838, 0.89, None),
    (3339.978, 1.2, (1.53172, 48.8)),
    (20.767, 5.79, None),
    (-27.912, 1.2, (1.60342, 38)),
    (25.103, 3.83, (1.497, 81.6)),  # 10
    (-287.27, 0.2, None),
    (43.279, 3.33, (1.61881, 63.8)),
    (-33.323, 1.0, None),
    (INF, 2.0, None),  # 14: stop
    (-179.73, 1.2, (1.61881, 63.8)),  # 15
    (39.888, 11.21, None),
    (97.181, 5.06, (1.8042, 46.5)),
    (-46.032, 1.1, None),
    (-38.096, 1.2, (1.69895, 30)),
    (-77.091, 37.11, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US9001440B2/embodiment-1")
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
