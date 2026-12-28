"""US8861085B2/example-7: camera lens, 7 elements, 35.48 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 35.48 / 2.05
HALF_FIELD = 31.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (87.691, 1.5, (1.51633, 64.1)),  # 1
    (18.94, 13.83, None),
    (INF, 5.38, None),
    (31.052, 12.52, (1.7725, 49.6)),
    (-25.943, 1.49, (1.6398, 34.5)),  # 5
    (-122.37, 1.99, None),
    (INF, 2.61, None),  # 7: stop
    (226.185, 1.15, (1.7725, 49.6)),
    (79.775, 6.46, None),
    (-16.669, 1.47, (1.69895, 30.1)),  # 10
    (74.368, 4.97, (1.804, 46.6)),
    (-21.842, 0.2, None),
    (-112.086, 2.7, (1.58313, 59.4)),
    (-42.096, 37.76, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -1.61591e-05, -1.80077e-08, -7.62243e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861085B2/example-7")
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
