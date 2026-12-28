"""US9247134B2/example-1: camera lens, 8 elements, 23 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 23 / 2.03
HALF_FIELD = 31.691

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.846, 1.5, (1.48749, 70.45)),  # 1
    (10.374, 10.169, None),
    (-13.584, 6.42, (1.91082, 35.25)),
    (-18.037, 0.2, None),
    (33.781, 4.667, (1.7725, 49.65)),  # 5
    (-20.395, 0.8, (1.84666, 23.78)),
    (-44.804, 0.8, None),
    (INF, 2.804, None),  # 8: stop
    (-111.572, 0.8, (1.497, 81.61)),
    (19.908, 5.83, None),  # 10
    (17.511, 5.608, (1.58313, 59.38)),
    (-22.234, 0.2, None),
    (219.229, 0.8, (1.60342, 38)),
    (10.314, 4.362, (1.497, 81.61)),
    (24.004, 17.041, None),  # 15
    (INF, 3.0, (1.5168, 64.2)),
    (INF, 1.001684, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.66952e-05, 4.68752e-08, 0.0),
    12: (0.0, 4.54598e-05, -1.74512e-09, 3.07624e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9247134B2/example-1")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
