"""US9201219B2/table-52: camera lens, 10 elements, 90.52 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.52 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1977.151, 2.5, (1.744, 44.9)),  # 1
    (49.169, 13.03, None),
    (60.871, 7.12, (1.8045, 39.6)),
    (1681.316, 4.89, None),
    (66.12, 10.98, (1.48749, 70.4)),  # 5
    (-118.685, 8.95, None),
    (-67.315, 1.8, (1.56732, 42.8)),
    (197.923, 3.79, None),
    (INF, 6.54, None),  # 9: stop
    (-35.792, 2.0, (1.64769, 33.8)),  # 10
    (1710.229, 7.52, (1.497, 81.6)),
    (-34.24, 2.05, None),
    (126.928, 6.0, (1.6935, 53.2)),
    (-112.336, 5.5, None),
    (4344.585, 1.65, (1.54814, 45.8)),  # 15
    (85.211, 2.94, None),
    (116.847, 3.62, (1.834, 37.3)),
    (-103.779, 7.17, None),
    (-73.685, 1.65, (1.62004, 36.3)),
    (153.595, 67.394384, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.091e-06, 3.256e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-52")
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
