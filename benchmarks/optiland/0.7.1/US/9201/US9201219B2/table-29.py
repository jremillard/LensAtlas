"""US9201219B2/table-29: camera lens, 10 elements, 89.97 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.97 / 2.88
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1693.954, 2.5, (1.65844, 50.8)),  # 1
    (41.055, 13.16, None),
    (56.198, 7.49, (1.8061, 33.3)),
    (341.413, 7.0, None),
    (68.292, 7.64, (1.497, 81.6)),  # 5
    (-117.375, 9.23, None),
    (-333.385, 2.0, (1.7725, 49.6)),
    (135.704, 5.32, None),
    (INF, 7.35, None),  # 9: stop
    (-35.492, 1.4, (1.74077, 27.8)),  # 10
    (168.532, 8.9, (1.497, 81.6)),
    (-34.595, 3.34, None),
    (58.068, 6.0, (1.80139, 45.5)),
    (-199.754, 5.68, None),
    (113.267, 1.5, (1.7552, 27.5)),  # 15
    (45.735, 5.96, None),
    (104.425, 5.27, (1.80518, 25.5)),
    (-105.748, 4.31, None),
    (-86.718, 1.45, (1.54814, 45.8)),
    (67.844, 66.7564, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.564e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-29")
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
