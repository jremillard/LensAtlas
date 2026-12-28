"""US9201219B2/table-25: camera lens, 10 elements, 89.19 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.19 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (461.94, 2.5, (1.72, 50.3)),  # 1
    (41.142, 15.54, None),
    (62.0, 7.49, (1.8061, 33.3)),
    (350.11, 8.0, None),
    (65.687, 7.64, (1.497, 81.6)),  # 5
    (-107.896, 10.82, None),
    (-358.74, 2.0, (1.8042, 46.5)),
    (141.717, 5.31, None),
    (INF, 8.04, None),  # 9: stop
    (-32.932, 1.4, (1.76182, 26.6)),  # 10
    (INF, 8.9, (1.497, 81.6)),
    (-33.21, 1.75, None),
    (65.433, 7.0, (1.80139, 45.5)),
    (-144.406, 5.68, None),
    (114.273, 1.5, (1.7552, 27.5)),  # 15
    (47.735, 5.7, None),
    (80.998, 5.75, (1.80518, 25.5)),
    (-92.183, 4.5, None),
    (-72.327, 1.45, (1.72342, 38)),
    (74.154, 66.769575, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.55e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-25")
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
