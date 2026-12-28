"""US9122040B2/table-4: wide-angle lens, 12 elements, 4.28 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 4.28 / 1.4
HALF_FIELD = 50.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.155, 2.0, (1.7433, 49.3)),  # 1
    (10.653, 9.683, None),
    (52.398, 1.2, (1.83481, 42.7)),
    (8.057, 2.292, None),
    (27.93, 3.725, (1.76182, 26.6)),  # 5
    (-12.554, 1.2, (1.618, 63.4)),
    (64.216, 2.49, None),
    (-10.2, 1.2, (1.92286, 20.9)),
    (-17.579, 0.05, None),
    (182.905, 4.465, (1.48749, 70.4)),  # 10
    (-10.556, 0.264, None),
    (14.453, 3.202, (1.70154, 41.2)),
    (-119.41, 1.8, None),
    (INF, 3.755, None),  # 14: stop
    (-9.413, 0.8, (1.6727, 32.2)),  # 15
    (6.823, 3.121, (1.497, 81.6)),
    (-32.893, 0.1, None),
    (15.69, 4.228, (1.85135, 40.1)),
    (-11.315, 0.8, None),
    (30.711, 0.8, (1.90366, 31.3)),  # 20
    (6.671, 3.879, (1.48749, 70.4)),
    (-26.371, 3.5, None),
    (INF, 1.1, (1.51633, 64.1)),
    (INF, 2.425141, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.523e-05, -1.923e-07, 6.168e-10, 4.222e-13),
    2: (0.0, -4.548e-05, -3.101e-07, -4.656e-09, 0.0),
    18: (0.0, -1.886e-04, -4.69e-07, 3.141e-08, 0.0),
    19: (0.0, 1.764e-04, -3.255e-06, 3.383e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9122040B2/table-4")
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
