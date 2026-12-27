"""US8934176B2/example-7: camera lens, 11 elements, 10.3 mm, f/3.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 10.3 / 3.64
HALF_FIELD = 39.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.0, 1.8, (1.7433, 49.32)),  # 1
    (8.5722, 5.23, None),
    (-31.9974, 0.8, (1.497, 81.54)),
    (25.7099, 0.15, None),
    (16.2678, 2.16, (1.84666, 23.78)),  # 5
    (33.0579, 17.8651, None),
    (27.356, 0.8, (1.79504, 28.69)),
    (12.7778, 2.62, (1.603, 65.44)),
    (-27.784, 2.3653, None),
    (INF, 0.68, None),  # 10
    (10.6214, 2.34, (1.603, 65.44)),
    (28.5797, 1.86, None),
    (INF, 1.1, None),  # 13: stop
    (-27.4165, 1.37, (1.82115, 24.06)),
    (-17.0648, 0.8, (1.755, 52.32)),  # 15
    (21.3149, 0.55, None),
    (INF, 3.2097, None),
    (18.9858, 2.05, (1.6779, 54.89)),
    (-30.446, 0.15, None),
    (155.5536, 0.8, (1.85026, 32.35)),  # 20
    (12.8042, 2.38, (1.603, 65.44)),
    (-74.184, 15.475644, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1972, -2.1183e-06, -2.6605e-09, 1.1966e-09, -3.0855e-11),
    14: (-8.4148, 2.7745e-05, -2.0384e-06, -2.7176e-07, -9.6003e-09),
    19: (-0.7017, 1.588e-04, 1.8851e-06, -5.0971e-08, 8.8426e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8934176B2/example-7")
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
