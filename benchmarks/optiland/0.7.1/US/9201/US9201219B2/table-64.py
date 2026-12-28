"""US9201219B2/table-64: camera lens, 10 elements, 89.77 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.77 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (305.177, 2.5, (1.72916, 54.7)),  # 1
    (41.868, 14.23, None),
    (58.765, 7.2, (1.7495, 35.3)),
    (INF, 3.02, None),
    (63.462, 10.89, (1.497, 81.6)),  # 5
    (-119.178, 8.58, None),
    (-117.585, 1.8, (1.64769, 33.8)),
    (101.926, 4.35, None),
    (INF, 6.72, None),  # 9: stop
    (-34.067, 2.0, (1.72825, 28.3)),  # 10
    (449.442, 8.64, (1.497, 81.6)),
    (-33.304, 0.25, None),
    (88.965, 4.96, (1.8061, 40.7)),
    (-109.811, 5.5, None),
    (594.325, 1.65, (1.72825, 28.3)),  # 15
    (66.581, 5.54, None),
    (120.345, 5.3, (1.80518, 25.5)),
    (-77.738, 6.24, None),
    (-60.917, 1.65, (1.64769, 33.8)),
    (185.828, 67.369818, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.192e-06, 1.752e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-64")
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
