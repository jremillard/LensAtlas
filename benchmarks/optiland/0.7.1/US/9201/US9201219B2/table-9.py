"""US9201219B2/table-9: camera lens, 11 elements, 90.07 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 90.07 / 2.85
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (396.791, 2.0, (1.7433, 49.2)),  # 1
    (41.655, 14.13, None),
    (55.722, 7.34, (1.8045, 39.6)),
    (925.902, 4.33, None),
    (79.513, 6.8, (1.497, 81.6)),  # 5
    (-130.947, 8.61, None),
    (-270.69, 1.45, (1.6398, 34.6)),
    (34.89, 4.44, (1.84666, 23.8)),
    (71.321, 6.22, None),
    (INF, 6.75, None),  # 10: stop
    (-37.654, 1.4, (1.72825, 28.3)),
    (64.373, 9.5, (1.497, 81.6)),
    (-36.125, 1.51, None),
    (56.221, 5.74, (1.80139, 45.5)),
    (-183.527, 5.68, None),  # 15
    (224.032, 1.5, (1.6727, 32.2)),
    (45.955, 5.03, None),
    (126.696, 5.01, (1.80518, 25.5)),
    (-90.517, 3.7, None),
    (-107.635, 1.45, (1.70154, 41.2)),  # 20
    (148.223, 70.111709, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.461e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-9")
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
