"""US9122040B2/table-1: wide-angle lens, 12 elements, 4.4 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 4.4 / 1.4
HALF_FIELD = 50.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.831, 3.0, (1.6935, 53.2)),  # 1
    (14.514, 6.441, None),
    (49.084, 2.0, (1.72916, 54.7)),
    (9.668, 2.5, None),
    (26.565, 1.4, (1.7725, 49.6)),  # 5
    (9.84, 6.749, None),
    (2347.999, 1.694, (1.51742, 52.2)),
    (16.068, 3.742, (1.8061, 33.3)),
    (553.547, 0.02, None),
    (29.029, 2.155, (1.755, 52.3)),  # 10
    (608.326, 0.1, None),
    (18.073, 2.968, (1.48749, 70.4)),
    (-44.066, 2.869, None),
    (INF, 3.581, None),  # 14: stop
    (-11.026, 0.8, (1.74077, 27.8)),  # 15
    (20.852, 2.796, (1.497, 81.6)),
    (-12.164, 0.1, None),
    (12.234, 3.43, (1.85135, 40.1)),
    (-24.722, 1.455, None),
    (145.412, 0.8, (1.90366, 31.3)),  # 20
    (6.87, 3.92, (1.58913, 61.2)),
    (-21.184, 3.419, None),
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 2.549759, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.729e-05, -2.347e-07, 3.8e-10),
    2: (0.0, 9.764e-05, 5.34e-08, -3.798e-09),
    18: (0.0, -9.27e-05, 8.367e-07, 0.0),
    19: (0.0, 1.505e-04, 1.694e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9122040B2/table-1")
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
