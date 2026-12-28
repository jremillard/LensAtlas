"""US10802246B2/data-3: camera lens, 11 elements, 48.5 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 48.5 / 1.85
HALF_FIELD = 24.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (95.041, 1.0, (1.8081, 22.8)),  # 1
    (38.945, 1.48, None),
    (59.345, 3.61, (1.8515, 40.8)),
    (-330.015, 4.05, None),
    (-95.39, 1.3, (1.51742, 52.4)),  # 5
    (21.646, 5.57, (1.8515, 40.8)),
    (104.652, 9.09, None),
    (INF, 8.29, None),  # 8: stop
    (53.28, 2.56, (1.6968, 55.5)),
    (-270.589, 3.86, None),  # 10
    (-34.319, 1.3, (1.58313, 59.4)),
    (92.703, 0.94, None),
    (-789.653, 7.71, (1.883, 40.8)),
    (-19.809, 1.0, (1.85478, 24.8)),
    (361.328, 4.16, None),  # 15
    (499.288, 7.5, (1.8515, 40.8)),
    (-33.275, 0.95, None),
    (260.676, 3.54, (1.788, 47.4)),
    (-101.202, 9.59, None),
    (-46.494, 1.7, (1.5927, 35.3)),  # 20
    (100.606, 15.796132, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.85554e-05, -1.50488e-08, -5.66749e-11, 2.00278e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10802246B2/data-3")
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
