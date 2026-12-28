"""US9201219B2/table-79: camera lens, 10 elements, 89.42 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.42 / 2.88
HALF_FIELD = 21.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2000.0, 2.1, (1.8042, 46.5)),  # 1
    (41.936, 11.95, None),
    (62.301, 6.62, (1.834, 37.3)),
    (-244.596, 3.03, None),
    (58.976, 9.0, (1.497, 81.6)),  # 5
    (-112.192, 6.0, None),
    (-109.325, 2.32, (1.70154, 41.2)),
    (102.768, 4.19, None),
    (INF, 8.34, None),  # 9: stop
    (-34.405, 2.0, (1.71736, 29.5)),  # 10
    (1257.628, 8.53, (1.497, 81.6)),
    (-33.94, 0.33, None),
    (167.258, 5.34, (1.80139, 45.5)),
    (-84.808, 5.5, None),
    (240.443, 2.0, (1.72342, 38)),  # 15
    (53.119, 4.71, None),
    (58.351, 6.24, (1.64769, 33.8)),
    (-82.972, 6.82, None),
    (-65.134, 1.69, (1.62004, 36.3)),
    (130.44, 67.68332, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.994e-07, 4.657e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-79")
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
