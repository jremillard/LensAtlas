"""US9201219B2/table-85: camera lens, 10 elements, 89.69 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 89.69 / 2.88
HALF_FIELD = 21.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1983.218, 2.1, (1.7725, 49.6)),  # 1
    (41.543, 12.48, None),
    (63.357, 6.97, (1.834, 37.3)),
    (-276.955, 3.03, None),
    (63.077, 10.0, (1.497, 81.6)),  # 5
    (-101.306, 6.01, None),
    (-95.007, 1.5, (1.6727, 32.2)),
    (119.475, 6.09, None),
    (INF, 6.98, None),  # 9: stop
    (-35.048, 1.5, (1.68893, 31.2)),  # 10
    (-1097.973, 7.49, (1.497, 81.6)),
    (-34.507, 0.25, None),
    (200.394, 5.33, (1.80139, 45.5)),
    (-80.342, 5.5, None),
    (-524.733, 1.5, (1.7433, 49.2)),  # 15
    (52.116, 3.27, None),
    (60.636, 6.92, (1.70154, 41.2)),
    (-75.048, 8.93, None),
    (-64.231, 1.5, (1.59551, 39.2)),
    (283.354, 67.040501, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.109e-06, 4.896e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-85")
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
