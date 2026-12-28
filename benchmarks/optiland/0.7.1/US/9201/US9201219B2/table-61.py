"""US9201219B2/table-61: camera lens, 10 elements, 89.99 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.99 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (350.638, 2.5, (1.713, 53.9)),  # 1
    (41.817, 13.01, None),
    (58.203, 7.06, (1.834, 37.3)),
    (782.988, 4.08, None),
    (64.861, 11.0, (1.497, 81.6)),  # 5
    (-121.379, 7.52, None),
    (-139.008, 1.8, (1.69895, 30)),
    (113.364, 5.49, None),
    (INF, 6.26, None),  # 9: stop
    (-36.57, 2.0, (1.8061, 33.3)),  # 10
    (269.178, 8.64, (1.497, 81.6)),
    (-33.267, 0.25, None),
    (99.829, 4.96, (1.80101, 40.9)),
    (-110.071, 8.1, None),
    (-1728.669, 1.65, (1.54814, 45.8)),  # 15
    (70.447, 3.34, None),
    (118.91, 5.3, (1.834, 37.3)),
    (-78.477, 5.09, None),
    (-60.343, 1.65, (1.59551, 39.2)),
    (138.948, 67.783045, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.125e-07, 2.098e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-61")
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
