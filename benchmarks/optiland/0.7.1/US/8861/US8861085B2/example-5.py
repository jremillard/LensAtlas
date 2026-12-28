"""US8861085B2/example-5: camera lens, 9 elements, 28.12 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 28.12 / 2.87
HALF_FIELD = 37.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (123.571, 2.61, (1.48749, 70.2)),  # 1
    (328.993, 0.2, None),
    (41.247, 1.5, (1.62041, 60.3)),
    (21.552, 12.06, None),
    (128.134, 1.5, (1.51633, 64.1)),  # 5
    (17.488, 8.48, None),
    (24.155, 4.37, (1.834, 37.2)),
    (-29.326, 1.6, (1.72825, 28.5)),
    (219.691, 2.11, None),
    (4173.16, 1.8, (1.72916, 54.7)),  # 10
    (-135.601, 2.0, None),
    (INF, 6.0, None),  # 12: stop
    (-15.119, 1.78, (1.7552, 27.5)),
    (-204.534, 3.76, (1.6516, 58.5)),
    (-17.65, 0.2, None),  # 15
    (-120.626, 3.0, (1.58313, 59.4)),
    (-23.486, 37.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -2.57033e-05, -2.05401e-09, -5.98214e-10, 2.17418e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861085B2/example-5")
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
