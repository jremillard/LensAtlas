"""US9841586B2/example-5: camera lens, 7 elements, 24.15 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 24.15 / 1.78
HALF_FIELD = 24.1239

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.7164, 3.7075, (1.94595, 18)),  # 1
    (178.4678, 1.8488, None),
    (-255.1506, 0.7, (1.84666, 23.8)),
    (11.7397, 15.1709, None),
    (-273.4632, 5.36, (1.5338, 55.6)),  # 5
    (-19.3263, 1.0357, None),
    (INF, 1.4643, None),  # 7: stop
    (28.3956, 4.1482, (1.72916, 54.7)),
    (-89.348, 1.3821, None),
    (42.8199, 2.3589, (1.6355, 23.9)),  # 10
    (10.5936, 7.4461, None),
    (22.1421, 5.911, (1.5338, 55.6)),
    (-24.3895, 7.6193, None),
    (-14.8482, 0.8, (1.5168, 64.2)),
    (-30.3507, 10.4301, None),  # 15
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 0.99272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (-14.0898, -4.06632e-05, 5.24314e-07, -1.82351e-08, 2.58975e-10, -6.08695e-13, -1.20636e-14, 7.23165e-17),
    6: (-1.07472, -3.07368e-05, -7.85089e-08, 2.97635e-10, -1.04537e-10, 2.75209e-12, -2.53195e-14, 8.30044e-17),
    10: (12.1551, -2.15878e-04, 2.35425e-06, -2.98953e-08, 7.56047e-11, 5.37545e-12, -7.93906e-14, 3.37126e-16),
    11: (-0.598312, -2.46478e-04, 3.41e-06, -3.62066e-08, -8.31722e-10, 3.90458e-11, -5.34728e-13, 2.51787e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9841586B2/example-5")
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
