"""US9201219B2/table-73: camera lens, 10 elements, 90.25 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.25 / 2.88
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1989.085, 2.5, (1.72916, 54.7)),  # 1
    (44.288, 11.69, None),
    (56.012, 7.23, (1.8045, 39.6)),
    (1118.068, 3.5, None),
    (69.627, 6.74, (1.48749, 70.4)),  # 5
    (-121.0, 6.19, None),
    (-146.248, 1.8, (1.56732, 42.8)),
    (118.599, 5.86, None),
    (INF, 11.87, None),  # 9: stop
    (-33.941, 2.0, (1.68893, 31.2)),  # 10
    (99.993, 9.62, (1.497, 81.6)),
    (-33.716, 0.25, None),
    (51.385, 6.28, (1.75501, 51.2)),
    (-227.297, 5.5, None),
    (277.107, 1.65, (1.72342, 38)),  # 15
    (45.41, 4.94, None),
    (123.939, 5.3, (1.80518, 25.5)),
    (-71.332, 5.27, None),
    (-72.121, 1.65, (1.6727, 32.2)),
    (141.151, 68.017127, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.793e-06, -1.276e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-73")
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
