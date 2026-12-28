"""US12791839B2/example-1: wide-angle lens, 5 elements, 21.4 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 21.4 / 5.6
HALF_FIELD = 45.367

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.738, 0.75, (1.881, 40.1)),  # 1
    (9.062, 1.16, None),
    (INF, 1.01, None),  # 3: stop
    (-7.257, 0.4, (1.80809, 22.8)),
    (-21.613, 0.1, None),  # 5
    (150.19, 2.39, (1.7725, 49.6)),
    (-10.27, 0.4, None),
    (49.181, 1.61, (1.881, 40.1)),
    (-38.91, 4.69, None),
    (-9.168, 1.3, (1.535, 55.7)),  # 10
    (-31.991, 12.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -4.41101e-04, -1.45607e-06, 6.00534e-08),
    11: (0.0, -1.19673e-04, 3.67228e-06, -1.93542e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791839B2/example-1")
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
