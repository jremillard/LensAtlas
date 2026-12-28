"""US10838201B2/data-2: camera lens, 15 elements, 51.1 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.1 / 1.25
HALF_FIELD = 22.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.11, 9.67, (1.804, 46.58)),  # 1
    (-68.243, 1.64, (1.68893, 31.07)),
    (52.862, 0.2, None),
    (42.184, 7.47, (2.001, 29.13)),
    (2510.576, 0.7, None),  # 5
    (99.979, 1.6, (1.65412, 39.68)),
    (24.508, 7.45, None),
    (-101.919, 1.34, (1.66565, 35.64)),
    (34.799, 5.56, (1.95375, 32.32)),
    (516.053, 2.44, None),  # 10
    (INF, 2.58, None),  # 11: stop
    (-1398.232, 10.02, (1.497, 81.54)),
    (-20.985, 1.29, (1.738, 32.26)),
    (251.143, 0.44, None),
    (87.566, 7.29, (1.76385, 48.51)),  # 15
    (-43.447, 1.28, (1.66565, 35.64)),
    (105.692, 1.79, None),
    (161.695, 7.96, (1.883, 40.8)),
    (-42.423, 1.95, None),
    (54.474, 8.77, (1.883, 40.8)),  # 20
    (-60.531, 1.54, (1.59551, 39.24)),
    (40.56, 7.14, None),
    (-58.17, 1.21, (1.673, 38.15)),
    (105.985, 5.08, (1.804, 46.58)),
    (-216.191, 14.6, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.44652e-06, -1.02693e-09, 1.91678e-12, -3.07794e-15, 2.00476e-18),
    18: (0.0, -2.17027e-06, 4.00496e-09, -1.90948e-11, 4.86536e-14, -4.89586e-17),
    25: (0.0, 3.50064e-06, -5.9867e-10, 1.34319e-11, -2.56798e-14, 2.5993e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10838201B2/data-2")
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
