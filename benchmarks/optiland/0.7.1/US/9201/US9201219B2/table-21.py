"""US9201219B2/table-21: camera lens, 11 elements, 88.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 88.8 / 2.88
HALF_FIELD = 21.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (658.496, 2.0, (1.72916, 54.7)),  # 1
    (43.844, 18.04, None),
    (57.724, 7.37, (1.8042, 46.5)),
    (-8802.094, 2.99, None),
    (91.086, 5.95, (1.497, 81.6)),  # 5
    (-182.284, 9.25, None),
    (-269.188, 1.45, (1.64769, 33.8)),
    (34.65, 4.56, (1.84666, 23.8)),
    (72.895, 6.2, None),
    (INF, 6.1, None),  # 10: stop
    (-48.574, 1.4, (1.71736, 29.5)),
    (43.801, 8.04, (1.497, 81.6)),
    (-66.443, 0.25, None),
    (69.46, 6.34, (1.80139, 45.5)),
    (-83.906, 5.68, None),  # 15
    (INF, 1.5, (1.56883, 56)),
    (54.405, 4.87, None),
    (169.367, 4.26, (1.8061, 33.3)),
    (-119.653, 2.98, None),
    (-506.702, 1.45, (1.6398, 34.6)),  # 20
    (156.398, 78.011858, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.67e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-21")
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
