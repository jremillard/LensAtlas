"""US12386162B2/example-1: camera lens, 10 elements, 51.59 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.59 / 1.85
HALF_FIELD = 22.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-37.21999, 1.8, (1.60342, 38)),  # 1
    (-301.75553, 2.422, None),
    (-50.10561, 3.35, (1.49782, 82.6)),
    (-32.5731, 0.2, None),
    (45.59156, 5.05, (1.8208, 42.7)),  # 5
    (-214.20431, 0.2, None),
    (24.72595, 7.194, (1.59319, 67.9)),
    (-5040.3805, 0.1, None),
    (1752.7868, 1.0, (1.60342, 38)),
    (18.45027, 5.608, None),  # 10
    (INF, 15.367, None),  # 11: stop
    (-23.43011, 1.0, (1.6727, 32.2)),
    (-582.82234, 0.2, None),
    (127.87476, 4.35, (1.8208, 42.7)),
    (-43.94757, 1.95, None),  # 15
    (-157.95993, 5.6, (1.603, 65.4)),
    (-28.8515, 3.0, None),
    (-374.08672, 3.2, (2.001, 29.1)),
    (-68.25108, 4.109, None),
    (-36.81307, 1.5, (1.69895, 30.1)),  # 20
    (177.0, 11.0, None),
    (INF, 1.6, (1.5168, 63.9)),
    (INF, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -1.10646e-06, -5.14585e-10),
    6: (0.0, 3.82437e-07, -2.48354e-10),
    14: (0.0, 2.59966e-06, 2.7857e-09),
    15: (0.0, 9.97453e-06, 1.00933e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-1")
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
# From surface 21, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[20:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
